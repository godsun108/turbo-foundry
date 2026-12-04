"""WP-72M: swept validation of actual backlash-adjusted rack profiles.

WP-72L generates the modified profiles and reference-pitch backlash budget.
WP-72H sweeps those exact regenerated polygons through the mesh cycle.
Analytical reference-pitch backlash and sampled polygon boundary clearance
are reported separately and are never treated as interchangeable.
"""
from __future__ import annotations

from c01_wp72h_swept_mesh import (
    screen_mesh_phase_convergence,
    screen_mesh_swept_clearance,
    screen_mesh_tolerance_matrix,
)
from c01_wp72l_backlash_profiles import generate_backlash_adjusted_mesh


MESHES = (
    ("MESH-10-60-A", (10, 60), (0.55, -0.55), 2.8),
    ("MESH-12-60", (12, 60), (0.45, -0.45), 2.88),
    ("MESH-10-40", (10, 40), (0.55, -0.55), 2.0),
    ("MESH-10-60-B", (10, 60), (0.55, -0.55), 2.8),
)
TARGET_BACKLASH_MM = (0.001, 0.002, 0.003, 0.004)


def validate_backlash_adjusted_mesh(*, mesh_id, teeth, profile_shifts,
        center_distance_mm, target_backlash_mm, module_mm=0.08,
        pressure_angle_deg=20.0, allocation=(0.5, 0.5),
        nominal_phase_samples=48, convergence_resolutions=(24, 48, 96),
        tolerance_phase_samples=12):
    """Generate, measure, and sweep one actual WP-72L adjusted mesh."""
    wp72l = generate_backlash_adjusted_mesh(
        mesh_id=mesh_id, teeth=teeth, profile_shifts=profile_shifts,
        target_backlash_mm=target_backlash_mm, module_mm=module_mm,
        pressure_angle_deg=pressure_angle_deg, allocation=allocation,
        center_distance_mm=center_distance_mm,
    )
    additions = tuple(
        member["allocated_backlash_mm"] for member in wp72l["members"]
    )
    if wp72l["status"] != "WP72L_PROFILE_AND_REFERENCE_THICKNESS_PASS":
        return {
            "mesh_id": mesh_id,
            "target_reference_pitch_backlash_mm": target_backlash_mm,
            "wp72l": wp72l,
            "status": "REJECT_WP72L_PROFILE_GATE",
            "swept_validation": None,
        }

    # Crucially, these calls pass the member-specific cutter additions into
    # WP-72H, which regenerates and sweeps those modified WP-72G polygons.
    nominal = screen_mesh_swept_clearance(
        teeth=teeth, shifts=profile_shifts,
        center_distance_mm=center_distance_mm, module_mm=module_mm,
        phase_samples=nominal_phase_samples,
        profile_additions_mm=additions,
    )
    convergence = screen_mesh_phase_convergence(
        teeth=teeth, shifts=profile_shifts,
        center_distance_mm=center_distance_mm, module_mm=module_mm,
        resolutions=convergence_resolutions,
        profile_additions_mm=additions,
    )
    tolerance = screen_mesh_tolerance_matrix(
        teeth=teeth, shifts=profile_shifts,
        center_distance_mm=center_distance_mm, module_mm=module_mm,
        phase_samples=tolerance_phase_samples,
        profile_additions_mm=additions,
    )

    nominal_pass = nominal["sweep"]["status"] == "SWEPT_CLEARANCE_SCREEN_PASS"
    convergence_pass = convergence["status"] == "PHASE_RESOLUTION_STABLE_SCREEN"
    tolerance_pass = tolerance["status"] == "TOLERANCE_MATRIX_SCREEN_PASS"
    passed = nominal_pass and convergence_pass and tolerance_pass
    return {
        "mesh_id": mesh_id,
        "teeth": list(teeth),
        "profile_shifts": list(profile_shifts),
        "center_distance_mm": center_distance_mm,
        "target_reference_pitch_backlash_mm": target_backlash_mm,
        "wp72l_reference_pitch_backlash_mm":
            wp72l["measured_reference_pitch_backlash_mm"],
        "wp72l_pair_backlash_residual_mm": wp72l["pair_backlash_residual_mm"],
        "member_cutter_additions_mm": list(additions),
        "wp72l_member_thicknesses_mm": [
            member["profile"]["reference_pitch_measurement"]
                ["reference_pitch_tooth_thickness_mm"]
            for member in wp72l["members"]
        ],
        "nominal_sweep": nominal["sweep"],
        "phase_convergence": convergence,
        "tolerance_matrix": tolerance,
        "status": "WP72M_SWEPT_ADJUSTED_PROFILE_SCREEN_PASS"
            if passed else "WP72M_SWEPT_ADJUSTED_PROFILE_REJECT_OR_UNRESOLVED",
        "release_flags": {
            "actual_wp72l_rack_adjusted_profiles_swept": True,
            "analytical_reference_pitch_backlash_measured": True,
            "sampled_polygon_boundary_gap_measured": True,
            "phase_grid_convergence_assessed": True,
            "center_distance_and_shift_sensitivity_assessed": True,
            "continuous_phase_collision_proof": False,
            "exact_cad_boolean": False,
            "three_dimensional_solid_validation": False,
            "production_tolerance_stack": False,
            "manufacturing_release": False,
        },
        "measurement_separation": {
            "reference_pitch_backlash_is_not_sampled_minimum_boundary_gap": True,
            "sampled_gap_definition": "minimum Euclidean separation of sampled 2-D tooth polygon boundaries over evaluated phase samples",
        },
    }


def generate_c01_wp72m_validation(*, module_mm=0.08,
        nominal_phase_samples=48, convergence_resolutions=(24, 48, 96),
        tolerance_phase_samples=12):
    """Evaluate four source mesh IDs at each 1–4 µm backlash target."""
    mesh_results = []
    for mesh_id, teeth, shifts, center in MESHES:
        cases = []
        for target in TARGET_BACKLASH_MM:
            result = validate_backlash_adjusted_mesh(
                mesh_id=mesh_id, teeth=teeth, profile_shifts=shifts,
                center_distance_mm=center, target_backlash_mm=target,
                module_mm=module_mm,
                nominal_phase_samples=nominal_phase_samples,
                convergence_resolutions=convergence_resolutions,
                tolerance_phase_samples=tolerance_phase_samples,
            )
            cases.append(result)
        mesh_results.append({
            "mesh_id": mesh_id,
            "teeth": list(teeth),
            "cases": cases,
            "status": "PASS" if all(
                case["status"] == "WP72M_SWEPT_ADJUSTED_PROFILE_SCREEN_PASS"
                for case in cases
            ) else "REJECT_OR_UNRESOLVED",
        })
    passed = all(row["status"] == "PASS" for row in mesh_results)
    return {
        "candidate_id": "C01-WP72M-BACKLASH-ADJUSTED-SWEPT-MESH-001",
        "status": "PROVISIONAL_ADJUSTED_PROFILE_SWEPT_2D_GATE_PASS"
            if passed else "PROVISIONAL_ADJUSTED_PROFILE_SWEPT_2D_GATE_REJECT_OR_UNRESOLVED",
        "module_mm": module_mm,
        "target_backlash_um": [value*1000.0 for value in TARGET_BACKLASH_MM],
        "mesh_instances": mesh_results,
        "release_flags": {
            "four_source_mesh_identifiers_preserved": True,
            "one_to_four_micrometre_targets_evaluated": True,
            "actual_backlash_adjusted_profiles_swept": True,
            "sampled_2d_only": True,
            "continuous_phase_collision_proof": False,
            "exact_cad_boolean": False,
            "three_dimensional_solid_validation": False,
            "production_tolerance_stack": False,
            "manufacturing_release": False,
        },
    }
