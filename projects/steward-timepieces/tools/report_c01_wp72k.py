"""Emit WP-72K reference-pitch backlash allocation receipts."""
import json

from c01_wp72k_backlash_allocation import allocate_reference_pitch_backlash

MESHES = [
    {"mesh_id": "MESH-10-60-A", "teeth": (10, 60), "shifts": (0.55, -0.55)},
    {"mesh_id": "MESH-12-60", "teeth": (12, 60), "shifts": (0.45, -0.45)},
    {"mesh_id": "MESH-10-40", "teeth": (10, 40), "shifts": (0.55, -0.55)},
    {"mesh_id": "MESH-10-60-B", "teeth": (10, 60), "shifts": (0.55, -0.55)},
]
TARGETS_MM = (0.001, 0.002, 0.003, 0.004)

def run_report():
    rows = []
    for mesh in MESHES:
        allocations = []
        for target in TARGETS_MM:
            result = allocate_reference_pitch_backlash(
                teeth=mesh["teeth"], profile_shifts=mesh["shifts"],
                target_backlash_mm=target, module_mm=0.08)
            allocations.append({
                "target_backlash_um": target * 1000.0,
                "achieved_reference_pitch_backlash_um":
                    result["achieved_reference_pitch_backlash_mm"] * 1000.0,
                "members": result["members"],
            })
        rows.append({"mesh_id": mesh["mesh_id"], "allocations": allocations})
    return {
        "candidate_id": "C01-WP72K-REFERENCE-PITCH-BACKLASH-ALLOCATION-001",
        "status": "ALLOCATION_BASIS_ONLY_PROFILE_INTEGRATION_PENDING",
        "method": "pair_level_reference_pitch_thickness_budget",
        "meshes": rows,
        "limitations": [
            "reference-pitch circular backlash target only; no target is selected",
            "rack cutter offsets are calculated but not yet applied to WP-72G geometry",
            "no regenerated involute/flank/fillet continuity or tooth-root verification",
            "no WP-72H swept-mesh rerun at an altered tooth profile",
            "no exact CAD solid, continuous-phase, 3D, tolerance, strength, or manufacturing validation",
        ],
    }

if __name__ == "__main__":
    print(json.dumps(run_report(), indent=2, sort_keys=True))
