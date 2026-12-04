"""WP-72N: backlash-adjusted centre-distance operating envelope."""
from __future__ import annotations

from c01_wp72h_swept_mesh import screen_mesh_swept_clearance
from c01_wp72l_backlash_profiles import generate_backlash_adjusted_mesh
from c01_wp72m_adjusted_swept_mesh import MESHES, TARGET_BACKLASH_MM


def evaluate_center_distance_envelope(*, mesh_id, teeth, profile_shifts,
        center_distance_mm, target_backlash_mm, offsets_um=(-5.0, -2.5, 0.0, 2.5, 5.0),
        module_mm=0.08, phase_samples=12):
    """Sweep one actual WP-72L profile set over a bounded centre-distance grid."""
    wp72l = generate_backlash_adjusted_mesh(
        mesh_id=mesh_id, teeth=teeth, profile_shifts=profile_shifts,
        target_backlash_mm=target_backlash_mm, module_mm=module_mm,
        center_distance_mm=center_distance_mm)
    if wp72l["status"] != "WP72L_PROFILE_AND_REFERENCE_THICKNESS_PASS":
        return {"mesh_id": mesh_id, "target_backlash_um": target_backlash_mm*1000,
                "status": "REJECT_WP72L_PROFILE_GATE", "samples": []}
    additions = tuple(member["allocated_backlash_mm"] for member in wp72l["members"])
    samples = []
    for offset_um in offsets_um:
        offset_mm = float(offset_um)/1000.0
        result = screen_mesh_swept_clearance(
            teeth=teeth, shifts=profile_shifts,
            center_distance_mm=center_distance_mm+offset_mm,
            module_mm=module_mm, phase_samples=phase_samples,
            profile_additions_mm=additions)
        sweep = result["sweep"]
        samples.append({
            "center_offset_um": float(offset_um),
            "center_distance_mm": center_distance_mm+offset_mm,
            "minimum_boundary_gap_um": sweep["minimum_boundary_gap_mm"]*1000.0,
            "status": sweep["status"],
            "interference": sweep["interference"],
        })
    safe = [row for row in samples if row["status"] == "SWEPT_CLEARANCE_SCREEN_PASS"]
    # This is a sampled grid, so report observed safe points, not a continuous interval.
    return {
        "mesh_id": mesh_id, "teeth": list(teeth),
        "target_backlash_um": target_backlash_mm*1000.0,
        "measured_reference_pitch_backlash_um":
            wp72l["measured_reference_pitch_backlash_mm"]*1000.0,
        "member_cutter_additions_um": [v*1000.0 for v in additions],
        "samples": samples,
        "observed_safe_offsets_um": [row["center_offset_um"] for row in safe],
        "most_negative_observed_safe_offset_um":
            min((row["center_offset_um"] for row in safe), default=None),
        "most_positive_observed_safe_offset_um":
            max((row["center_offset_um"] for row in safe), default=None),
        "status": "CENTER_DISTANCE_GRID_HAS_SAFE_SAMPLES" if safe
            else "CENTER_DISTANCE_GRID_NO_SAFE_SAMPLES",
        "scope": "sampled 2-D polygon sweep at discrete centre-distance offsets",
    }


def generate_c01_wp72n_envelope(*, offsets_um=(-5.0, -2.5, 0.0, 2.5, 5.0),
        module_mm=0.08, phase_samples=12):
    meshes = []
    for mesh_id, teeth, shifts, center in MESHES:
        cases = [evaluate_center_distance_envelope(
            mesh_id=mesh_id, teeth=teeth, profile_shifts=shifts,
            center_distance_mm=center, target_backlash_mm=target,
            offsets_um=offsets_um, module_mm=module_mm,
            phase_samples=phase_samples) for target in TARGET_BACKLASH_MM]
        meshes.append({"mesh_id": mesh_id, "cases": cases})
    return {
        "candidate_id": "C01-WP72N-CENTRE-DISTANCE-OPERATING-ENVELOPE-001",
        "status": "SAMPLED_ENVELOPE_COMPLETE",
        "module_mm": module_mm, "phase_samples": phase_samples,
        "offsets_um": list(offsets_um), "mesh_instances": meshes,
        "release_flags": {
            "actual_backlash_adjusted_profiles_used": True,
            "discrete_center_distance_grid_evaluated": True,
            "continuous_safe_interval_proven": False,
            "continuous_phase_collision_proof": False,
            "exact_cad_boolean": False,
            "three_dimensional_validation": False,
            "production_tolerance_stack": False,
            "manufacturing_release": False,
        },
    }
