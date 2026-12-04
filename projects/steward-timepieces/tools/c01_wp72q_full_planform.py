"""WP-72Q: full-circumference 2-D gear-planform interference screen.

Models every tooth polygon on both wheels plus each exact circular root disk.
Checks all cross-wheel tooth pairs and each wheel's root disk against every
opposing tooth through a sampled mesh phase cycle. This is not exact CAD,
continuous-phase proof, or 3-D axial/hub validation.
"""
from __future__ import annotations

from math import hypot, isfinite, pi

from c01_wp72g_shifted_rack import generate_shifted_tooth
from c01_wp72h_swept_mesh import (
    _bounds, _box_gap, _inside, _point_segment_distance,
    _polygon_relation, _transform,
)
from c01_wp72l_backlash_profiles import generate_backlash_adjusted_mesh


class WP72QError(ValueError):
    pass


def _circle_polygon_gap(center, radius, polygon):
    """Exact circle-vs-polygon distance for the polygon's straight edges."""
    if _inside(center, polygon):
        return True, 0.0
    distances = [
        _point_segment_distance(center, polygon[i], polygon[(i + 1) % len(polygon)])
        for i in range(len(polygon))
    ]
    minimum = min(distances)
    if minimum <= radius:
        return True, 0.0
    return False, minimum - radius


def _full_gear_teeth(profile, teeth, angle, center):
    pitch = 2.0 * pi / teeth
    return [
        _transform(profile["closed_xy_mm"], angle + k * pitch, center)
        for k in range(teeth)
    ]


def screen_full_gear_planform(*, teeth, shifts, center_distance_mm,
        module_mm, profile_additions_mm, phase_samples=48,
        phase_angles_rad=None):
    """Screen complete tooth circumferences and root disks over sampled phase."""
    if not isinstance(teeth, (tuple, list)) or len(teeth) != 2:
        raise WP72QError("teeth must contain two tooth counts")
    if any(isinstance(z, bool) or not isinstance(z, int) or z < 6 for z in teeth):
        raise WP72QError("tooth counts must be integers >= 6")
    if not isinstance(shifts, (tuple, list)) or len(shifts) != 2:
        raise WP72QError("shifts must contain two profile-shift values")
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not isfinite(v)
            for v in shifts):
        raise WP72QError("profile shifts must be finite numeric values")
    if not isinstance(profile_additions_mm, (tuple, list)) or len(profile_additions_mm) != 2:
        raise WP72QError("profile additions must contain two values")
    if any(isinstance(v, bool) or not isinstance(v, (int, float))
            or not isfinite(v) or v < 0 for v in profile_additions_mm):
        raise WP72QError("profile additions must be finite nonnegative values")
    if isinstance(phase_samples, bool) or not isinstance(phase_samples, int) or not 12 <= phase_samples <= 768:
        raise WP72QError("phase_samples must be 12..768")
    if (isinstance(center_distance_mm, bool)
            or not isinstance(center_distance_mm, (int, float))
            or not isfinite(center_distance_mm) or center_distance_mm <= 0):
        raise WP72QError("centre distance must be finite and positive")
    if (isinstance(module_mm, bool) or not isinstance(module_mm, (int, float))
            or not isfinite(module_mm) or module_mm <= 0):
        raise WP72QError("module must be finite and positive")
    z1, z2 = teeth
    c = float(center_distance_mm)
    m = float(module_mm)

    profiles = [
        generate_shifted_tooth(
            teeth=z, profile_shift=x, module_mm=m,
            rack_cutter_tooth_thickness_addition_mm=addition,
        )
        for z, x, addition in zip(teeth, shifts, profile_additions_mm)
    ]
    if any(p.get("status") != "SHIFTED_PROFILE_2D_SCREEN_PASS" for p in profiles):
        return {
            "status": "REJECT_PROFILE_GATE", "interference": None,
            "phase_samples": phase_samples,
        }
    p1, p2 = profiles
    root1, root2 = p1["root_radius_mm"], p2["root_radius_mm"]
    root_root_gap = c - root1 - root2
    if root_root_gap <= 0:
        return {
            "status": "FULL_GEAR_ROOT_DISK_INTERFERENCE",
            "interference": True, "root_disk_gap_mm": root_root_gap,
            "phase_samples": phase_samples,
        }

    min_gap = root_root_gap
    min_feature = "root_disk_to_root_disk"
    min_phase = 0.0
    total_pairs = 0
    root_checks = 0
    tooth_pairs = 0
    pitch1, pitch2 = 2.0 * pi / z1, 2.0 * pi / z2
    if phase_angles_rad is None:
        phases = [pitch1 * step / phase_samples
                  for step in range(phase_samples + 1)]
        grid_kind = "uniform_full_cycle"
    else:
        if not isinstance(phase_angles_rad, (tuple, list)) or len(phase_angles_rad) < 2:
            raise WP72QError("phase_angles_rad must contain at least two values")
        phases = []
        for value in phase_angles_rad:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise WP72QError("phase angles must be finite numeric values")
            value = float(value)
            if not isfinite(value) or value < 0.0 or value > pitch1:
                raise WP72QError("phase angles must be finite and within one pinion pitch")
            phases.append(value)
        if any(phases[i] >= phases[i + 1] for i in range(len(phases) - 1)):
            raise WP72QError("phase angles must be strictly increasing")
        if abs(phases[0]) > 1e-12 or abs(phases[-1] - pitch1) > 1e-12:
            raise WP72QError("explicit phase grid must include both full-cycle endpoints")
        grid_kind = "explicit_adaptive_full_cycle"
    phase_steps = [phases[i + 1] - phases[i] for i in range(len(phases) - 1)]
    phase_step = min(phase_steps)
    phase_gap_profile = []

    for step, phi in enumerate(phases):
        phase_min_gap = root_root_gap
        gear1 = _full_gear_teeth(p1, z1, phi, (0.0, 0.0))
        gear2_base = pi + pi / z2 - phi * z1 / z2
        gear2 = _full_gear_teeth(p2, z2, gear2_base, (c, 0.0))
        boxes1 = [_bounds(poly) for poly in gear1]
        boxes2 = [_bounds(poly) for poly in gear2]

        # Every tooth on each wheel is checked against the opposing root disk.
        for poly in gear1:
            overlap, gap = _circle_polygon_gap((c, 0.0), root2, poly)
            root_checks += 1
            if overlap:
                return {
                    "status": "FULL_GEAR_TOOTH_ROOT_INTERFERENCE",
                    "interference": True, "phase_rad": phi,
                    "phase_index": step, "feature_pair": "gear1_tooth_vs_gear2_root_disk",
                    "root_checks": root_checks, "tooth_pairs": tooth_pairs,
                    "phase_samples": phase_samples,
                }
            if gap < phase_min_gap:
                phase_min_gap = gap
            if gap < min_gap:
                min_gap, min_feature, min_phase = gap, "gear1_tooth_vs_gear2_root_disk", phi

        for poly in gear2:
            overlap, gap = _circle_polygon_gap((0.0, 0.0), root1, poly)
            root_checks += 1
            if overlap:
                return {
                    "status": "FULL_GEAR_TOOTH_ROOT_INTERFERENCE",
                    "interference": True, "phase_rad": phi,
                    "phase_index": step, "feature_pair": "gear2_tooth_vs_gear1_root_disk",
                    "root_checks": root_checks, "tooth_pairs": tooth_pairs,
                    "phase_samples": phase_samples,
                }
            if gap < phase_min_gap:
                phase_min_gap = gap
            if gap < min_gap:
                min_gap, min_feature, min_phase = gap, "gear2_tooth_vs_gear1_root_disk", phi

        # All z1*z2 tooth pairs are considered. Disjoint AABBs provide a
        # conservative lower bound; overlapping boxes receive polygon testing.
        for i, poly1 in enumerate(gear1):
            for j, poly2 in enumerate(gear2):
                total_pairs += 1
                box_gap = _box_gap(boxes1[i], boxes2[j])
                if box_gap > phase_min_gap:
                    continue
                tooth_pairs += 1
                overlap, gap = _polygon_relation(poly1, poly2)
                if overlap:
                    return {
                        "status": "FULL_GEAR_TOOTH_TOOTH_INTERFERENCE",
                        "interference": True, "phase_rad": phi,
                        "phase_index": step, "tooth_pair": [i, j],
                        "root_checks": root_checks, "tooth_pairs": tooth_pairs,
                        "phase_samples": phase_samples,
                    }
                if gap < phase_min_gap:
                    phase_min_gap = gap
                if gap < min_gap:
                    min_gap, min_feature, min_phase = gap, "tooth_tooth", phi
        phase_gap_profile.append({
            "phase_rad": phi,
            "minimum_gap_mm": phase_min_gap,
        })

    return {
        "status": "FULL_GEAR_PLANFORM_SAMPLED_SCREEN_PASS",
        "interference": False,
        "minimum_conservative_sampled_gap_mm": min_gap,
        "minimum_gap_feature_pair": min_feature,
        "minimum_gap_phase_rad": min_phase,
        "root_disk_to_root_disk_gap_mm": root_root_gap,
        "phase_samples": len(phases) - 1,
        "phase_pose_count": len(phases),
        "phase_grid_kind": grid_kind,
        "minimum_phase_spacing_deg": phase_step * 180.0 / pi,
        "phase_gap_profile_mm": phase_gap_profile,
        "tooth_count_pair": [z1, z2],
        "full_tooth_polygons_per_phase": z1 + z2,
        "root_circle_checks": root_checks,
        "all_tooth_pair_candidates": total_pairs,
        "polygon_pairs_narrow_phase_tested": tooth_pairs,
        "method": "all_teeth_plus_exact_root_circles_sampled_2d_planform",
        "release_flags": {
            "complete_tooth_circumference_represented": True,
            "root_disk_to_opposing_teeth_checked": True,
            "all_cross_wheel_tooth_pairs_considered": True,
            "continuous_phase_proof": False,
            "exact_cad_boolean": False,
            "hub_and_axial_geometry": False,
            "three_dimensional_validation": False,
            "manufacturing_release": False,
        },
    }


def generate_c01_wp72q_full_planform(*, module_mm=0.08, phase_samples=48):
    """Evaluate all four source mesh IDs at 1–4 µm actual rack backlash."""
    from c01_wp72m_adjusted_swept_mesh import MESHES, TARGET_BACKLASH_MM

    mesh_results = []
    for mesh_id, teeth, shifts, center in MESHES:
        cases = []
        for target in TARGET_BACKLASH_MM:
            wp72l = generate_backlash_adjusted_mesh(
                mesh_id=mesh_id, teeth=teeth, profile_shifts=shifts,
                target_backlash_mm=target, module_mm=module_mm,
                center_distance_mm=center,
            )
            additions = tuple(member["allocated_backlash_mm"] for member in wp72l["members"])
            if wp72l["status"] != "WP72L_PROFILE_AND_REFERENCE_THICKNESS_PASS":
                result = {"status": "REJECT_WP72L_PROFILE_GATE", "interference": None}
            else:
                result = screen_full_gear_planform(
                    teeth=teeth, shifts=shifts, center_distance_mm=center,
                    module_mm=module_mm, profile_additions_mm=additions,
                    phase_samples=phase_samples,
                )
            cases.append({
                "target_backlash_um": target * 1000.0,
                "reference_pitch_backlash_um":
                    wp72l["measured_reference_pitch_backlash_mm"] * 1000.0,
                "member_cutter_additions_um": [v * 1000.0 for v in additions],
                "result": result,
                "status": result["status"],
            })
        mesh_results.append({
            "mesh_id": mesh_id, "teeth": list(teeth), "cases": cases,
            "status": "PASS" if all(
                c["status"] == "FULL_GEAR_PLANFORM_SAMPLED_SCREEN_PASS"
                for c in cases
            ) else "REJECT_OR_UNRESOLVED",
        })
    all_pass = all(row["status"] == "PASS" for row in mesh_results)
    return {
        "candidate_id": "C01-WP72Q-FULL-CIRCUMFERENCE-2D-PLANFORM-001",
        "status": "ALL_FULL_PLANFORMS_SAMPLED_CLEAR" if all_pass
            else "SOME_FULL_PLANFORMS_REJECTED_OR_UNRESOLVED",
        "module_mm": module_mm,
        "phase_samples": phase_samples,
        "mesh_instances": mesh_results,
        "release_flags": {
            "actual_wp72l_backlash_adjusted_profiles_used": True,
            "complete_tooth_circumference_represented": True,
            "root_disks_checked_against_opposing_teeth": True,
            "all_cross_wheel_tooth_pairs_considered": True,
            "continuous_phase_proof": False,
            "exact_cad_boolean": False,
            "hub_and_axial_geometry": False,
            "three_dimensional_validation": False,
            "manufacturing_release": False,
        },
    }
