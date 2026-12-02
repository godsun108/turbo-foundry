"""Emit WP-72M actual adjusted-profile swept-mesh validation receipt."""
import json
from c01_wp72m_adjusted_swept_mesh import generate_c01_wp72m_validation

result = generate_c01_wp72m_validation(
    module_mm=0.08,
    nominal_phase_samples=48,
    convergence_resolutions=(24, 48, 96),
    tolerance_phase_samples=12,
)
summary = {
    "candidate_id": result["candidate_id"],
    "status": result["status"],
    "target_backlash_um": result["target_backlash_um"],
    "meshes": [{
        "mesh_id": mesh["mesh_id"],
        "status": mesh["status"],
        "cases": [{
            "target_reference_pitch_backlash_um":
                case["target_reference_pitch_backlash_mm"]*1000.0,
            "measured_reference_pitch_backlash_um":
                case.get("wp72l_reference_pitch_backlash_mm", 0.0)*1000.0,
            "member_cutter_additions_um": [
                value*1000.0 for value in case.get("member_cutter_additions_mm", [])
            ],
            "sampled_minimum_boundary_gap_um":
                case["nominal_sweep"]["minimum_boundary_gap_mm"]*1000.0
                if case.get("nominal_sweep") else None,
            "nominal_sweep_status":
                case["nominal_sweep"]["status"] if case.get("nominal_sweep") else None,
            "phase_convergence_status":
                case["phase_convergence"]["status"] if case.get("phase_convergence") else None,
            "tolerance_status":
                case["tolerance_matrix"]["status"] if case.get("tolerance_matrix") else None,
            "status": case["status"],
        } for case in mesh["cases"]],
    } for mesh in result["mesh_instances"]],
    "release_flags": result["release_flags"],
}
print(json.dumps(summary, indent=2, sort_keys=True))
if result["status"] != "PROVISIONAL_ADJUSTED_PROFILE_SWEPT_2D_GATE_PASS":
    print("ENGINEERING_DISPOSITION: adjusted candidate rejected or unresolved; do not release.")
else:
    print("ENGINEERING_DISPOSITION: provisional adjusted-profile sampled-2D gate passed; further gates remain.")
