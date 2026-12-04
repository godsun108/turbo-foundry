"""WP-72O fine-grid centre-distance boundary receipt."""
import json
from c01_wp72o_center_distance_refinement import generate_c01_wp72o_refinement

result = generate_c01_wp72o_refinement(module_mm=0.08, phase_samples=24)
summary = {
    "candidate_id": result["candidate_id"],
    "status": result["status"],
    "module_mm": result["module_mm"],
    "phase_samples": result["phase_samples"],
    "meshes": [{
        "mesh_id": mesh["mesh_id"],
        "cases": [{
            "target_backlash_um": case["target_backlash_um"],
            "measured_reference_pitch_backlash_um":
                case.get("measured_reference_pitch_backlash_um"),
            "member_cutter_additions_um": case.get("member_cutter_additions_um"),
            "refinement_grid": case.get("refinement_grid"),
            "observed_safe_offsets_um": case.get("observed_safe_offsets_um", []),
            "observed_boundary_bracket_um":
                case.get("observed_boundary_bracket_um"),
            "boundary_note": case.get("boundary_note"),
            "samples": case.get("samples", []),
            "status": case.get("status"),
        } for case in mesh["cases"]],
    } for mesh in result["mesh_instances"]],
    "release_flags": result["release_flags"],
}
print(json.dumps(summary, indent=2, sort_keys=True))
print("ENGINEERING_DISPOSITION: fine discrete boundary brackets only; no continuous-phase or manufacturing release.")
