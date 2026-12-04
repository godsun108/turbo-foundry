"""WP-72R adaptive refinement of WP-72Q full-planform minimum gaps.

This is an empirical sampled-grid refinement of each case's global minimum
phase. It is not a continuous-phase proof, exact CAD validation, or release.
"""
from __future__ import annotations

from math import isfinite, pi

from c01_wp72l_backlash_profiles import generate_backlash_adjusted_mesh
from c01_wp72m_adjusted_swept_mesh import MESHES, TARGET_BACKLASH_MM
from c01_wp72q_full_planform import screen_full_gear_planform


class WP72RError(ValueError):
    pass


def build_refinement_phase_grid(*, teeth, center_phase_rad, half_width_rad,
        base_samples=48, points_per_window=17,
        retained_phase_angles_rad=None):
    """Preserve the full-cycle coarse grid and add a wrapped local phase grid."""
    if not isinstance(teeth, (tuple, list)) or len(teeth) != 2:
        raise WP72RError("teeth must contain two tooth counts")
    z1 = teeth[0]
    if isinstance(z1, bool) or not isinstance(z1, int) or z1 < 6:
        raise WP72RError("pinion tooth count must be an integer >= 6")
    if isinstance(base_samples, bool) or not isinstance(base_samples, int) or base_samples < 2:
        raise WP72RError("base_samples must be an integer >= 2")
    if isinstance(points_per_window, bool) or not isinstance(points_per_window, int) or points_per_window < 3 or points_per_window % 2 == 0:
        raise WP72RError("points_per_window must be an odd integer >= 3")
    if (isinstance(center_phase_rad, bool) or not isinstance(center_phase_rad, (int, float))
            or not isfinite(center_phase_rad)):
        raise WP72RError("center phase must be finite")
    if (isinstance(half_width_rad, bool) or not isinstance(half_width_rad, (int, float))
            or not isfinite(half_width_rad) or half_width_rad <= 0):
        raise WP72RError("half width must be finite and positive")

    pitch = 2.0 * pi / z1
    center = float(center_phase_rad) % pitch
    half_width = min(float(half_width_rad), pitch)
    phases = {
        pitch if i == base_samples else round(pitch * i / base_samples, 14)
        for i in range(base_samples + 1)
    }
    for index in range(points_per_window):
        raw = center - half_width + 2.0 * half_width * index / (points_per_window - 1)
        wrapped = raw % pitch
        if wrapped < 1e-14 or pitch - wrapped < 1e-14:
            wrapped = 0.0
        phases.add(round(wrapped, 14))
    if retained_phase_angles_rad is not None:
        if not isinstance(retained_phase_angles_rad, (tuple, list)):
            raise WP72RError("retained phase angles must be a sequence")
        for value in retained_phase_angles_rad:
            if (isinstance(value, bool) or not isinstance(value, (int, float))
                    or not isfinite(value) or value < 0.0 or value > pitch):
                raise WP72RError("retained phase angles must be finite and within one pinion pitch")
            phases.add(float(value))
    phases.add(0.0)
    phases.add(pitch)
    return sorted(phases)


def _circular_distance(a, b, period):
    delta = abs((a - b) % period)
    return min(delta, period - delta)


def refine_full_planform_case(*, mesh_id, teeth, shifts, center_distance_mm,
        target_backlash_mm, module_mm=0.08, base_samples=48,
        refinement_levels=3, points_per_window=17,
        convergence_tolerance_um=0.01):
    """Refine the global full-planform minimum for one actual WP-72L mesh."""
    if isinstance(refinement_levels, bool) or not isinstance(refinement_levels, int) or not 1 <= refinement_levels <= 6:
        raise WP72RError("refinement_levels must be 1..6")
    if isinstance(convergence_tolerance_um, bool) or not isinstance(convergence_tolerance_um, (int, float)) or not isfinite(convergence_tolerance_um) or convergence_tolerance_um < 0:
        raise WP72RError("convergence tolerance must be finite and nonnegative")

    wp72l = generate_backlash_adjusted_mesh(
        mesh_id=mesh_id, teeth=teeth, profile_shifts=shifts,
        target_backlash_mm=target_backlash_mm, module_mm=module_mm,
        center_distance_mm=center_distance_mm,
    )
    additions = tuple(member["allocated_backlash_mm"] for member in wp72l["members"])
    base = {
        "mesh_id": mesh_id,
        "teeth": list(teeth),
        "profile_shifts": list(shifts),
        "center_distance_mm": center_distance_mm,
        "target_backlash_um": target_backlash_mm * 1000.0,
        "measured_reference_pitch_backlash_um":
            wp72l["measured_reference_pitch_backlash_mm"] * 1000.0,
        "member_cutter_additions_um": [value * 1000.0 for value in additions],
    }
    if wp72l["status"] != "WP72L_PROFILE_AND_REFERENCE_THICKNESS_PASS":
        return {
            **base, "status": "WP72R_REJECT_PROFILE_GATE",
            "wp72l_status": wp72l["status"], "refinement_history": [],
        }

    coarse = screen_full_gear_planform(
        teeth=teeth, shifts=shifts, center_distance_mm=center_distance_mm,
        module_mm=module_mm, profile_additions_mm=additions,
        phase_samples=base_samples,
    )
    if coarse["status"] != "FULL_GEAR_PLANFORM_SAMPLED_SCREEN_PASS":
        return {
            **base, "status": "WP72R_REJECT_OR_UNRESOLVED_COARSE_SCREEN",
            "coarse_result": coarse, "refinement_history": [],
        }

    pitch = 2.0 * pi / teeth[0]
    coarse_step = pitch / base_samples
    center = coarse["minimum_gap_phase_rad"]
    half_width = coarse_step
    retained_phase_angles = [
        pitch if index == base_samples
        else round(pitch * index / base_samples, 14)
        for index in range(base_samples + 1)
    ]
    history = [{
        "level": 0,
        "phase_pose_count": coarse["phase_pose_count"],
        "minimum_gap_um": coarse["minimum_conservative_sampled_gap_mm"] * 1000.0,
        "minimum_gap_feature_pair": coarse["minimum_gap_feature_pair"],
        "minimum_gap_phase_rad": coarse["minimum_gap_phase_rad"],
        "phase_grid_kind": coarse["phase_grid_kind"],
        "local_window_half_width_deg": None,
        "local_grid_spacing_deg": coarse_step * 180.0 / pi,
        "boundary_limited": False,
    }]
    global_gaps_um = [history[0]["minimum_gap_um"]]
    boundary_limited = False
    final_result = coarse

    for level in range(1, refinement_levels + 1):
        phase_grid = build_refinement_phase_grid(
            teeth=teeth, center_phase_rad=center,
            half_width_rad=half_width, base_samples=base_samples,
            points_per_window=points_per_window,
            retained_phase_angles_rad=retained_phase_angles,
        )
        retained_phase_angles = phase_grid
        result = screen_full_gear_planform(
            teeth=teeth, shifts=shifts, center_distance_mm=center_distance_mm,
            module_mm=module_mm, profile_additions_mm=additions,
            phase_samples=base_samples, phase_angles_rad=phase_grid,
        )
        final_result = result
        if result["status"] != "FULL_GEAR_PLANFORM_SAMPLED_SCREEN_PASS":
            history.append({
                "level": level,
                "phase_pose_count": len(phase_grid),
                "status": result["status"],
                "minimum_gap_phase_rad": result.get("phase_rad"),
            })
            return {
                **base, "status": "WP72R_REJECT_SAMPLED_INTERFERENCE",
                "refinement_history": history, "final_result": result,
                "release_flags": {
                    "full_circumference_sampled": True,
                    "adaptive_local_phase_refinement": True,
                    "continuous_phase_proof": False,
                    "exact_cad_boolean": False,
                    "three_dimensional_validation": False,
                    "manufacturing_release": False,
                },
            }

        # Find the best phase within the active local window, accounting for
        # wraparound at the 0 / one-pinion-pitch boundary.
        local_rows = [
            row for row in result["phase_gap_profile_mm"]
            if _circular_distance(row["phase_rad"], center, pitch)
                <= half_width + 1e-11
        ]
        if not local_rows:
            raise WP72RError("adaptive phase window unexpectedly contains no samples")
        local_best = min(local_rows, key=lambda row: row["minimum_gap_mm"])
        local_phase = local_best["phase_rad"]
        local_gap_um = local_best["minimum_gap_mm"] * 1000.0
        local_step = 2.0 * half_width / (points_per_window - 1)
        at_window_edge = (
            abs(_circular_distance(local_phase, center, pitch) - half_width)
            <= max(1e-10, local_step * 1e-6)
        )
        boundary_limited = boundary_limited or at_window_edge
        global_gap_um = result["minimum_conservative_sampled_gap_mm"] * 1000.0
        global_gaps_um.append(global_gap_um)
        history.append({
            "level": level,
            "phase_pose_count": len(phase_grid),
            "minimum_gap_um": global_gap_um,
            "minimum_gap_feature_pair": result["minimum_gap_feature_pair"],
            "minimum_gap_phase_rad": result["minimum_gap_phase_rad"],
            "local_window_best_gap_um": local_gap_um,
            "local_window_best_phase_rad": local_phase,
            "phase_grid_kind": result["phase_grid_kind"],
            "local_window_half_width_deg": half_width * 180.0 / pi,
            "local_grid_spacing_deg": local_step * 180.0 / pi,
            "boundary_limited": at_window_edge,
        })
        center = local_phase
        # Next half-window equals the previous local sample spacing.
        half_width = local_step

    deltas_um = [
        abs(global_gaps_um[i] - global_gaps_um[i - 1])
        for i in range(1, len(global_gaps_um))
    ]
    converged = bool(deltas_um) and deltas_um[-1] <= convergence_tolerance_um
    stable = converged and not boundary_limited
    return {
        **base,
        "status": "WP72R_EMPIRICAL_PHASE_MINIMUM_STABLE"
            if stable else "WP72R_PHASE_REFINEMENT_UNRESOLVED",
        "coarse_phase_samples": base_samples,
        "refinement_levels_completed": refinement_levels,
        "successive_global_minimum_gap_deltas_um": deltas_um,
        "convergence_tolerance_um": convergence_tolerance_um,
        "empirical_gap_convergence": converged,
        "refinement_window_boundary_limited": boundary_limited,
        "refinement_history": history,
        "final_minimum_gap_um":
            final_result["minimum_conservative_sampled_gap_mm"] * 1000.0,
        "final_minimum_gap_feature_pair":
            final_result["minimum_gap_feature_pair"],
        "final_minimum_gap_phase_rad":
            final_result["minimum_gap_phase_rad"],
        "final_phase_pose_count": final_result["phase_pose_count"],
        "release_flags": {
            "actual_wp72l_backlash_adjusted_profiles_used": True,
            "full_circumference_sampled": True,
            "all_tooth_pairs_and_root_disks_checked": True,
            "adaptive_local_phase_refinement": True,
            "empirical_minimum_gap_convergence_assessed": True,
            "continuous_phase_proof": False,
            "exact_cad_boolean": False,
            "hub_and_axial_geometry": False,
            "three_dimensional_validation": False,
            "production_tolerance_stack": False,
            "manufacturing_release": False,
        },
        "scope": (
            "full-circumference 2-D polygonal planform at coarse full-cycle "
            "poses plus nested local phase samples around each case's global "
            "minimum; empirical convergence only"
        ),
    }


def generate_c01_wp72r_adaptive_planform(*, module_mm=0.08,
        base_samples=48, refinement_levels=3, points_per_window=17,
        convergence_tolerance_um=0.01):
    """Run adaptive full-planform refinement for all 16 source mesh/target cases."""
    mesh_results = []
    for mesh_id, teeth, shifts, center in MESHES:
        cases = []
        for target in TARGET_BACKLASH_MM:
            cases.append(refine_full_planform_case(
                mesh_id=mesh_id, teeth=teeth, shifts=shifts,
                center_distance_mm=center, target_backlash_mm=target,
                module_mm=module_mm, base_samples=base_samples,
                refinement_levels=refinement_levels,
                points_per_window=points_per_window,
                convergence_tolerance_um=convergence_tolerance_um,
            ))
        mesh_results.append({
            "mesh_id": mesh_id,
            "teeth": list(teeth),
            "cases": cases,
            "status": "EMPIRICALLY_STABLE" if all(
                case["status"] == "WP72R_EMPIRICAL_PHASE_MINIMUM_STABLE"
                for case in cases
            ) else "REJECT_OR_UNRESOLVED",
        })
    all_stable = all(row["status"] == "EMPIRICALLY_STABLE" for row in mesh_results)
    return {
        "candidate_id": "C01-WP72R-ADAPTIVE-FULL-PLANFORM-PHASE-REFINEMENT-001",
        "status": "ALL_CASES_EMPIRICALLY_REFINED" if all_stable
            else "SOME_CASES_REJECTED_OR_UNRESOLVED",
        "module_mm": module_mm,
        "base_samples_per_mesh_cycle": base_samples,
        "refinement_levels": refinement_levels,
        "points_per_local_window": points_per_window,
        "convergence_tolerance_um": convergence_tolerance_um,
        "mesh_instances": mesh_results,
        "release_flags": {
            "all_four_source_mesh_ids_preserved": True,
            "one_to_four_micrometre_backlash_targets_evaluated": True,
            "full_circumference_2d_planform": True,
            "adaptive_minimum_phase_refinement": True,
            "continuous_phase_proof": False,
            "exact_cad_boolean": False,
            "three_dimensional_validation": False,
            "manufacturing_release": False,
        },
    }
