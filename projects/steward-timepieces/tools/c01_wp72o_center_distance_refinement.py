"""WP-72O: fine-grid refinement of the WP-72N centre-distance boundary."""
from __future__ import annotations

from c01_wp72n_center_distance_envelope import evaluate_center_distance_envelope
from c01_wp72m_adjusted_swept_mesh import MESHES, TARGET_BACKLASH_MM


def _refinement_offsets(target_backlash_mm):
    target_um = round(target_backlash_mm * 1000.0)
    if target_um == 1:
        low, high = -3.0, 1.0
    elif target_um in (2, 3):
        low, high = -5.5, -1.5
    elif target_um == 4:
        low, high = -8.0, -4.0
    else:
        raise ValueError("WP-72O refines only the controlled 1–4 µm target grid")
    count = 17
    step = (high - low) / (count - 1)
    return tuple(round(low + i * step, 6) for i in range(count))


def generate_c01_wp72o_refinement(*, module_mm=0.08, phase_samples=24):
    meshes = []
    for mesh_id, teeth, shifts, center in MESHES:
        cases = []
        for target in TARGET_BACKLASH_MM:
            offsets = _refinement_offsets(target)
            result = evaluate_center_distance_envelope(
                mesh_id=mesh_id, teeth=teeth, profile_shifts=shifts,
                center_distance_mm=center, target_backlash_mm=target,
                offsets_um=offsets, module_mm=module_mm,
                phase_samples=phase_samples)
            safe = result.get("observed_safe_offsets_um", [])
            unsafe = [row["center_offset_um"] for row in result.get("samples", [])
                      if row.get("interference")]
            step = offsets[1] - offsets[0]
            low_unsafe = max(unsafe) if unsafe else None
            high_safe = min(safe) if safe else None
            adjacent = (low_unsafe is not None and high_safe is not None
                        and 0 < high_safe - low_unsafe <= step + 1e-9)
            result["refinement_grid"] = {
                "sample_count": len(offsets),
                "step_um": round(step, 6),
                "low_um": offsets[0],
                "high_um": offsets[-1],
            }
            result["observed_boundary_bracket_um"] = (
                [low_unsafe, high_safe] if adjacent else None
            )
            result["boundary_note"] = (
                "Adjacent sampled safe/unsafe bracket only; not a continuous limit."
                if adjacent
                else "No adjacent safe/unsafe bracket established within this grid."
            )
            cases.append(result)
        meshes.append({"mesh_id": mesh_id, "cases": cases})
    return {
        "candidate_id": "C01-WP72O-FINE-CENTRE-DISTANCE-BOUNDARY-001",
        "status": "FINE_GRID_COMPLETE",
        "module_mm": module_mm,
        "phase_samples": phase_samples,
        "mesh_instances": meshes,
        "release_flags": {
            "actual_backlash_adjusted_profiles_used": True,
            "fine_discrete_center_distance_grid": True,
            "adjacent_sample_boundary_brackets_reported": True,
            "continuous_safe_interval_proven": False,
            "continuous_phase_collision_proof": False,
            "exact_cad_boolean": False,
            "three_dimensional_validation": False,
            "manufacturing_release": False,
        },
    }
