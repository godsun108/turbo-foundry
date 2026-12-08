"""Minimal exact-kernel acceptance probe for the C-01 CAD pipeline.

Requires the open-source cadquery-ocp wheel. This verifies that the installed
OpenCascade kernel can create, Boolean-intersect, validate, export and re-import
a STEP solid. The synthetic boxes are software fixtures only; they are not
watch geometry and do not validate a C-01 gear mesh or movement.
"""
from __future__ import annotations

import json
import tempfile
from pathlib import Path


def run_probe() -> dict:
    try:
        from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
        from OCP.BRepCheck import BRepCheck_Analyzer
        from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
        from OCP.IFSelect import IFSelect_RetDone
        from OCP.STEPControl import STEPControl_AsIs, STEPControl_Reader, STEPControl_Writer
        from OCP.TopAbs import TopAbs_SOLID
        from OCP.TopExp import TopExp_Explorer
    except Exception as exc:
        raise RuntimeError(
            "OpenCascade Python bindings unavailable; install cadquery-ocp"
        ) from exc

    first = BRepPrimAPI_MakeBox(2.0, 2.0, 2.0).Shape()
    second = BRepPrimAPI_MakeBox(1.0, 1.0, 1.0).Shape()
    common = BRepAlgoAPI_Common(first, second)
    common.Build()
    if not common.IsDone():
        raise RuntimeError("OpenCascade Boolean common operation did not complete")
    intersection = common.Shape()
    if intersection.IsNull() or not BRepCheck_Analyzer(intersection).IsValid():
        raise RuntimeError("Boolean intersection is null or invalid")

    solids = TopExp_Explorer(intersection, TopAbs_SOLID)
    if not solids.More():
        raise RuntimeError("Boolean intersection contains no solid")

    with tempfile.TemporaryDirectory(prefix="c01-ocp-") as temp_dir:
        step_path = Path(temp_dir) / "kernel_fixture.step"
        writer = STEPControl_Writer()
        writer.Transfer(intersection, STEPControl_AsIs)
        if writer.Write(str(step_path)) != IFSelect_RetDone:
            raise RuntimeError("STEP export failed")
        reader = STEPControl_Reader()
        if reader.ReadFile(str(step_path)) != IFSelect_RetDone:
            raise RuntimeError("STEP re-import read failed")
        if reader.TransferRoots() <= 0:
            raise RuntimeError("STEP re-import transferred no roots")
        restored = reader.OneShape()
        if restored.IsNull() or not BRepCheck_Analyzer(restored).IsValid():
            raise RuntimeError("STEP re-import produced an invalid shape")
        restored_solids = TopExp_Explorer(restored, TopAbs_SOLID)
        if not restored_solids.More():
            raise RuntimeError("STEP re-import contains no solid")

    return {
        "kernel": "OpenCascade via OCP",
        "boolean_common": "PASS",
        "boolean_result_valid": True,
        "step_round_trip": "PASS",
        "step_result_valid": True,
        "fixture": "overlapping_unit_test_boxes_not_watch_geometry",
        "disposition": "KERNEL_CAPABILITY_VERIFIED_NOT_C01_GEOMETRY_VALIDATED",
    }


if __name__ == "__main__":
    print(json.dumps(run_probe(), indent=2, sort_keys=True))
