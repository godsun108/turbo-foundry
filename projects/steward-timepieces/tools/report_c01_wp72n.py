"""Emit WP-72N sampled centre-distance operating-envelope receipt."""
import json
from c01_wp72n_center_distance_envelope import generate_c01_wp72n_envelope

result = generate_c01_wp72n_envelope(
    offsets_um=(-5.0, -2.5, 0.0, 2.5, 5.0),
    module_mm=0.08,
    phase_samples=12,
)
summary = {
    "candidate_id": result["candidate_id"],
    "status": result["status"],
    "offset_grid_um": result["offsets_um"],
    "phase_samples": result["phase_samples"],
    "meshes": [{
        "mesh_id": mesh["mesh_id"],
        "cases": [{
            "target_backlash_um": case["target_backlash_um"],
            "measured_reference_pitch_backlash_um":
                case.get("measured_reference_pitch_backlash_um"),
            "member_cutter_additions_um":
                case.get("member_cutter_additions_um"),
            "observed_safe_offsets_um": case.get("observed_safe_offsets_um", []),
            "most_negative_observed_safe_offset_um":
                case.get("most_negative_observed_safe_offset_um"),
            "most_positive_observed_safe_offset_um":
                case.get("most_positive_observed_safe_offset_um"),
            "samples": case.get("samples", []),
            "status": case["status"],
        } for case in mesh["cases"]],
    } for mesh in result["mesh_instances"]],
    "release_flags": result["release_flags"],
}
print(json.dumps(summary, indent=2, sort_keys=True))
print("ENGINEERING_DISPOSITION: discrete sampled envelope only; no continuous tolerance or manufacturing release.")
