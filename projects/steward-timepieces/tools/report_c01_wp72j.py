"""WP-72J report: analytical backlash response and target centre distances."""
import json

from c01_wp72j_backlash_basis import center_distance_for_backlash, operating_backlash


MESHES = [
    {"mesh_id": "MESH-10-60-A", "teeth": (10, 60), "shifts": (0.55, -0.55), "center": 2.8},
    {"mesh_id": "MESH-12-60", "teeth": (12, 60), "shifts": (0.45, -0.45), "center": 2.88},
    {"mesh_id": "MESH-10-40", "teeth": (10, 40), "shifts": (0.55, -0.55), "center": 2.0},
    {"mesh_id": "MESH-10-60-B", "teeth": (10, 60), "shifts": (0.55, -0.55), "center": 2.8},
]
TARGETS_MM = (0.001, 0.002, 0.003, 0.004)


def run_report():
    rows = []
    for mesh in MESHES:
        baseline = operating_backlash(teeth=mesh["teeth"], module_mm=0.08,
            center_distance_mm=mesh["center"], profile_shifts=mesh["shifts"])
        offsets = []
        a0 = baseline["reference_center_distance_mm"]
        for delta in (-0.005, 0.0, 0.005):
            offsets.append(operating_backlash(teeth=mesh["teeth"],
                module_mm=0.08, center_distance_mm=a0 + delta,
                profile_shifts=mesh["shifts"]))
        targets = [center_distance_for_backlash(teeth=mesh["teeth"],
            target_backlash_mm=target, module_mm=0.08,
            profile_shifts=mesh["shifts"]) for target in TARGETS_MM]
        rows.append({
            "mesh_id": mesh["mesh_id"],
            "reference": baseline,
            "center_offset_sensitivity": offsets,
            "target_backlash_solutions": targets,
        })
    return {
        "candidate_id": "C01-WP72J-INVOLUTE-BACKLASH-BASIS-001",
        "status": "ANALYTICAL_DESIGN_BASIS_ONLY_NO_BACKLASH_TARGET_SELECTED",
        "method": "standard_involute_working_pressure_angle_zero_sum_shift_pair",
        "target_backlash_um_sweep": [v * 1000.0 for v in TARGETS_MM],
        "meshes": rows,
        "limitations": [
            "assumes ideal involute conjugate geometry and zero-sum profile shifts",
            "does not yet alter WP-72G generated tooth polygons",
            "does not model manufacturing error, elastic deflection, wear, lubrication, temperature, or load",
            "every solved centre distance requires renewed WP-72H and CAD-kernel checks",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run_report(), indent=2, sort_keys=True))
