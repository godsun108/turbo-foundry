"""Emit the WP-72H engineering screen receipt for CI logs."""
import json
from c01_wp72h_swept_mesh import generate_c01_wp72h_validation

result = generate_c01_wp72h_validation(
    phase_samples=96, tolerance_phase_samples=12)
summary = {
    "candidate_id": result["candidate_id"],
    "status": result["status"],
    "meshes": [{
        "mesh_id": item["mesh_id"],
        "status": item["status"],
        "minimum_boundary_gap_mm": item["nominal_sweep"]["minimum_boundary_gap_mm"],
        "nominal_phase_samples": item["nominal_sweep"]["phase_samples"],
        "phase_convergence_deltas_mm": item["phase_convergence"]["successive_gap_deltas_mm"],
        "phase_convergence_status": item["phase_convergence"]["status"],
        "tolerance_case_count": item["tolerance_matrix"]["case_count"],
        "tolerance_status": item["tolerance_matrix"]["status"],
        "tolerance_cases": [{
            "center_offset_mm": row["center_offset_mm"],
            "shift_perturbation": row["shift_perturbation"],
            "status": row["result"]["status"],
            "minimum_boundary_gap_mm": row["result"]["minimum_boundary_gap_mm"],
        } for row in item["tolerance_matrix"]["cases"]],
    } for item in result["mesh_instances"]],
    "release_flags": result["release_flags"],
}
print(json.dumps(summary, indent=2, sort_keys=True))
# A rejected engineering candidate is a valid diagnostic result, not a
# software-test failure. CI validates that the screen executes and emits its
# disposition; the JSON status remains the explicit engineering acceptance gate.
if result["status"] != "PROVISIONAL_SWEPT_2D_GATE_PASS":
    print("ENGINEERING_DISPOSITION: candidate rejected or unresolved; do not release.")
else:
    print("ENGINEERING_DISPOSITION: provisional sampled-2D screen passed; further gates remain.")
