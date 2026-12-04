"""Run the WP-72L actual rack-cutter backlash profile screen."""
import json
from c01_wp72l_backlash_profiles import generate_backlash_adjusted_mesh

MESHES = [
    ("MESH-10-60-A", (10, 60), (0.55, -0.55), 2.8),
    ("MESH-12-60", (12, 60), (0.45, -0.45), 2.88),
    ("MESH-10-40", (10, 40), (0.55, -0.55), 2.0),
    ("MESH-10-60-B", (10, 60), (0.55, -0.55), 2.8),
]
TARGETS_MM = (0.001, 0.002, 0.003, 0.004)


def run_report():
    rows = []
    for mesh_id, teeth, shifts, center in MESHES:
        cases = []
        for target in TARGETS_MM:
            result = generate_backlash_adjusted_mesh(
                mesh_id=mesh_id, teeth=teeth, profile_shifts=shifts,
                target_backlash_mm=target, module_mm=0.08,
                center_distance_mm=center)
            cases.append({
                "target_backlash_um": target*1000.0,
                "measured_backlash_um": result["measured_reference_pitch_backlash_mm"]*1000.0,
                "residual_um": result["pair_backlash_residual_mm"]*1000.0,
                "status": result["status"],
                "members": [{
                    "teeth": member["profile"]["teeth"],
                    "profile_shift": member["profile"]["profile_shift"],
                    "cutter_addition_um": member["allocated_backlash_mm"]*1000.0,
                    "measured_tooth_thickness_um":
                        member["profile"]["reference_pitch_measurement"]
                            ["reference_pitch_tooth_thickness_mm"]*1000.0,
                    "thickness_residual_um":
                        member["profile"]["reference_pitch_thickness_residual_mm"]*1000.0,
                    "profile_status": member["profile"]["status"],
                } for member in result["members"]],
            })
        rows.append({"mesh_id": mesh_id, "cases": cases})
    return {
        "candidate_id": "C01-WP72L-ACTUAL-RACK-BACKLASH-PROFILE-001",
        "status": "SAMPLED_2D_PROFILE_SCREEN_ONLY",
        "meshes": rows,
        "limitations": [
            "reference-pitch circular backlash only",
            "WP-72H swept-mesh revalidation remains a separate gate",
            "no continuous-phase or 3-D CAD solid collision proof",
            "no tolerance, strength, lubrication, thermal, or manufacturing qualification",
            "no backlash target selected",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run_report(), indent=2, sort_keys=True))
