"""Build exact OpenCascade wires and planar faces from controlled WP-72L profiles.

This is the first CAD-kernel ingestion of actual C-01 source geometry. It
validates profile closure and kernel B-rep faces only; no 3-D gear blanks,
contact, axial stack, tolerance, or manufacturing release is claimed.
"""
from __future__ import annotations

import json
from pathlib import Path
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace, BRepBuilderAPI_MakePolygon
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRep import BRep_Builder
from OCP.TopAbs import TopAbs_FACE
from OCP.TopExp import TopExp_Explorer
from OCP.TopoDS import TopoDS_Compound
from OCP.IFSelect import IFSelect_RetDone
from OCP.STEPControl import STEPControl_AsIs, STEPControl_Reader, STEPControl_Writer
from OCP.gp import gp_Pnt

from c01_wp72l_backlash_profiles import generate_backlash_adjusted_mesh
from c01_wp72m_adjusted_swept_mesh import MESHES, TARGET_BACKLASH_MM


def profile_to_face(profile):
    points = profile.get("closed_xy_mm")
    if profile.get("status") != "SHIFTED_PROFILE_2D_SCREEN_PASS":
        raise RuntimeError(f"source profile rejected: {profile.get('status')}")
    if not isinstance(points, list) or len(points) < 8:
        raise RuntimeError("source profile does not contain a closed polygon")
    builder = BRepBuilderAPI_MakePolygon()
    for point in points:
        if (not isinstance(point, (tuple, list)) or len(point) != 2
                or any(not isinstance(v, (int, float)) for v in point)):
            raise RuntimeError("profile contains malformed XY point")
        builder.Add(gp_Pnt(float(point[0]), float(point[1]), 0.0))
    builder.Close()
    if not builder.IsDone():
        raise RuntimeError("OpenCascade failed to build closed profile wire")
    wire = builder.Wire()
    face_builder = BRepBuilderAPI_MakeFace(wire)
    if not face_builder.IsDone():
        raise RuntimeError("OpenCascade failed to build planar profile face")
    face = face_builder.Face()
    if face.IsNull() or not BRepCheck_Analyzer(face).IsValid():
        raise RuntimeError("OpenCascade profile face is null or invalid")
    explorer = TopExp_Explorer(face, TopAbs_FACE)
    if not explorer.More():
        raise RuntimeError("profile B-rep contains no face")
    return face


def run_acceptance():
    records = []
    compound = TopoDS_Compound()
    compound_builder = BRep_Builder()
    compound_builder.MakeCompound(compound)
    for mesh_id, teeth, shifts, center in MESHES:
        for target in TARGET_BACKLASH_MM:
            mesh = generate_backlash_adjusted_mesh(
                mesh_id=mesh_id, teeth=teeth, profile_shifts=shifts,
                target_backlash_mm=target, module_mm=0.08,
                center_distance_mm=center,
            )
            if mesh["status"] != "WP72L_PROFILE_AND_REFERENCE_THICKNESS_PASS":
                raise RuntimeError(
                    f"{mesh_id} at {target * 1000:g} um failed WP-72L: "
                    f"{mesh['status']}"
                )
            member_results = []
            for member in mesh["members"]:
                face = profile_to_face(member["profile"])
                compound_builder.Add(compound, face)
                member_results.append({
                    "member": member["member"],
                    "profile_id": member["profile"]["profile_id"],
                    "points": len(member["profile"]["closed_xy_mm"]),
                    "kernel_face_valid": not face.IsNull(),
                })
            records.append({
                "mesh_id": mesh_id,
                "teeth": list(teeth),
                "target_backlash_um": target * 1000.0,
                "members": member_results,
                "status": "OCP_PLANAR_PROFILE_FACE_PASS",
            })
    artifact_dir = Path("artifacts")
    artifact_dir.mkdir(parents=True, exist_ok=True)
    step_path = artifact_dir / "c01_wp72l_profiles.step"
    writer = STEPControl_Writer()
    transfer_status = writer.Transfer(compound, STEPControl_AsIs)
    if transfer_status != IFSelect_RetDone:
        raise RuntimeError(f"STEP transfer failed: {transfer_status}")
    write_status = writer.Write(str(step_path))
    if write_status != IFSelect_RetDone:
        raise RuntimeError(f"STEP write failed: {write_status}")
    reader = STEPControl_Reader()
    read_status = reader.ReadFile(str(step_path))
    if read_status != IFSelect_RetDone or reader.TransferRoots() <= 0:
        raise RuntimeError("STEP round-trip import failed")
    imported = reader.OneShape()
    if imported.IsNull() or not BRepCheck_Analyzer(imported).IsValid():
        raise RuntimeError("STEP round-trip shape is null or invalid")
    imported_face_count = 0
    imported_faces = TopExp_Explorer(imported, TopAbs_FACE)
    while imported_faces.More():
        imported_face_count += 1
        imported_faces.Next()
    expected_face_count = sum(len(row["members"]) for row in records)
    if imported_face_count != expected_face_count:
        raise RuntimeError(
            f"STEP round-trip face count mismatch: {imported_face_count} != {expected_face_count}"
        )
    return {
        "candidate_id": "C01-WP72L-TO-OCP-PLANAR-FACES-001",
        "status": "ALL_SOURCE_PROFILES_IMPORTED_AS_VALID_BREP_FACES",
        "source": "WP-72L rack-generated backlash-adjusted profiles",
        "module_mm": 0.08,
        "mesh_instances": len(MESHES),
        "backlash_targets_um": [value * 1000.0 for value in TARGET_BACKLASH_MM],
        "profile_faces_validated": expected_face_count,
        "step_export": str(step_path),
        "step_round_trip_valid": True,
        "step_round_trip_face_count": imported_face_count,
        "cases": records,
        "release_flags": {
            "actual_wp72l_profile_coordinates_used": True,
            "closed_kernel_wires_built": True,
            "planar_brep_faces_validated": True,
            "exact_3d_gear_solids": False,
            "gear_pair_boolean_clearance": False,
            "continuous_phase_contact_validation": False,
            "axial_and_hub_geometry": False,
            "manufacturing_tolerance_stack": False,
            "manufacturing_release": False,
        },
        "disposition": "REAL_C01_2D_PROFILE_GEOMETRY_KERNEL_INGESTION_ONLY",
    }


if __name__ == "__main__":
    print(json.dumps(run_acceptance(), indent=2, sort_keys=True))
