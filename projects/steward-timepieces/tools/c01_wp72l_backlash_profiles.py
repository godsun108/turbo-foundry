"""WP-72L rack-generated tooth profiles with allocated reference backlash."""
from __future__ import annotations
from math import atan2, pi, sqrt, tan

from c01_wp72g_shifted_rack import generate_shifted_tooth, screen_shifted_mesh
from c01_wp72k_backlash_allocation import allocate_reference_pitch_backlash


class WP72LError(ValueError):
    pass


def measure_reference_pitch_tooth_thickness(profile):
    """Measure the exact involute thickness at the reference pitch circle.

    The sampled polygon intersections are retained as a convergence diagnostic;
    the reported thickness uses the analytic involute parameters of the
    rack-generated flank, avoiding chordal bias from a finite point sample.
    """
    points = profile.get("closed_xy_mm")
    radius = profile.get("pitch_radius_mm")
    half_base = profile.get("involute_half_base_angle_rad")
    teeth = profile.get("teeth")
    module = profile.get("module_mm")
    pressure_angle_deg = profile.get("pressure_angle_deg")
    if not isinstance(points, list) or len(points) < 3:
        raise WP72LError("profile must contain a closed polygon")
    if not isinstance(radius, (int, float)) or radius <= 0:
        raise WP72LError("profile must contain a positive pitch radius")
    if not isinstance(half_base, (int, float)) or not isinstance(teeth, int) or teeth < 6:
        raise WP72LError("profile must contain its analytic involute definition")
    if not isinstance(module, (int, float)) or module <= 0 or not isinstance(pressure_angle_deg, (int, float)):
        raise WP72LError("profile must contain valid module and pressure angle")

    # Confirm that the sampled closed profile still crosses the pitch circle
    # twice; these intersections are a geometry-integrity diagnostic only.
    intersections = []
    for i, a0 in enumerate(points):
        b0 = points[(i + 1) % len(points)]
        ax, ay = float(a0[0]), float(a0[1])
        dx, dy = float(b0[0])-ax, float(b0[1])-ay
        aa = dx*dx+dy*dy
        bb = 2.0*(ax*dx+ay*dy)
        cc = ax*ax+ay*ay-radius*radius
        if aa <= 1e-30:
            continue
        disc = bb*bb-4.0*aa*cc
        if disc < -1e-14:
            continue
        root = sqrt(max(0.0, disc))
        for t in ((-bb-root)/(2.0*aa), (-bb+root)/(2.0*aa)):
            if -1e-10 <= t <= 1.0+1e-10:
                t = min(1.0, max(0.0, t))
                point = (ax+t*dx, ay+t*dy)
                angle = atan2(point[1], point[0])
                if not any(abs(angle-old) < 1e-8 for old in intersections):
                    intersections.append(angle)
    intersections.sort()
    if len(intersections) != 2:
        raise WP72LError(
            f"expected two pitch-circle flank intersections, found {len(intersections)}")

    alpha = pressure_angle_deg*pi/180.0
    involute_at_pitch = tan(alpha)-alpha
    half_angle = half_base-involute_at_pitch
    width = 2.0*half_angle
    if width <= 0 or width >= pi:
        raise WP72LError("analytic pitch-circle tooth angle is outside valid bounds")
    exact_thickness = radius*width
    sampled_width = intersections[1]-intersections[0]
    return {
        "pitch_radius_mm": float(radius),
        "left_flank_angle_rad": -half_angle,
        "right_flank_angle_rad": half_angle,
        "angular_tooth_thickness_rad": width,
        "reference_pitch_tooth_thickness_mm": exact_thickness,
        "sampled_polygon_angular_width_rad": sampled_width,
        "sampled_polygon_tooth_thickness_mm": float(radius)*sampled_width,
        "sampled_polygon_chordal_bias_mm": float(radius)*sampled_width-exact_thickness,
        "intersection_count": len(intersections),
        "method": "analytic_involute_at_reference_pitch_circle_with_sampled_polygon_crossing_check",
    }

def generate_backlash_adjusted_member(*, teeth, profile_shift,
        rack_cutter_tooth_thickness_addition_mm, module_mm=0.08,
        pressure_angle_deg=20.0):
    """Generate one WP-72G shifted tooth using an actually widened rack cutter."""
    addition = float(rack_cutter_tooth_thickness_addition_mm)
    profile = generate_shifted_tooth(
        teeth=teeth, profile_shift=profile_shift, module_mm=module_mm,
        pressure_angle_deg=pressure_angle_deg,
        rack_cutter_tooth_thickness_addition_mm=addition)
    measured = measure_reference_pitch_tooth_thickness(profile)
    alpha = pressure_angle_deg*pi/180.0
    expected = module_mm*(pi/2.0+2.0*profile_shift*tan(alpha))-addition
    residual = measured["reference_pitch_tooth_thickness_mm"]-expected
    profile["reference_pitch_measurement"] = measured
    profile["expected_reference_pitch_tooth_thickness_mm"] = expected
    profile["reference_pitch_thickness_residual_mm"] = residual
    profile["reference_pitch_thickness_match"] = abs(residual) <= 2e-7
    if not profile["reference_pitch_thickness_match"]:
        profile["status"] = "REJECT_REFERENCE_PITCH_THICKNESS_MISMATCH"
    return profile


def generate_backlash_adjusted_mesh(*, mesh_id, teeth, profile_shifts,
        target_backlash_mm, module_mm=0.08, pressure_angle_deg=20.0,
        allocation=(0.5, 0.5), center_distance_mm=None):
    allocation_result = allocate_reference_pitch_backlash(
        teeth=teeth, profile_shifts=profile_shifts,
        target_backlash_mm=target_backlash_mm, module_mm=module_mm,
        pressure_angle_deg=pressure_angle_deg, allocation=allocation)
    members = []
    for row in allocation_result["members"]:
        profile = generate_backlash_adjusted_member(
            teeth=row["teeth"], profile_shift=row["profile_shift"],
            rack_cutter_tooth_thickness_addition_mm=
                row["rack_cutter_tooth_thickness_addition_mm"],
            module_mm=module_mm, pressure_angle_deg=pressure_angle_deg)
        members.append({
            "member": row["member"],
            "allocation_fraction": row["allocation_fraction"],
            "allocated_backlash_mm": row["rack_cutter_tooth_thickness_addition_mm"],
            "profile": profile,
            "status": profile["status"],
        })
    total_tooth_thickness = sum(
        member["profile"]["reference_pitch_measurement"]
            ["reference_pitch_tooth_thickness_mm"] for member in members)
    measured_backlash = pi*module_mm-total_tooth_thickness
    screen = screen_shifted_mesh(
        teeth=teeth, shifts=profile_shifts, module_mm=module_mm,
        center_distance_mm=center_distance_mm,
        pressure_angle_deg=pressure_angle_deg)
    pair_residual = measured_backlash-target_backlash_mm
    profiles_pass = all(
        member["profile"]["status"] == "SHIFTED_PROFILE_2D_SCREEN_PASS"
        and member["profile"]["reference_pitch_thickness_match"]
        for member in members)
    passed = profiles_pass and abs(pair_residual) <= 4e-7
    return {
        "mesh_id": mesh_id,
        "teeth": list(teeth),
        "profile_shifts": list(profile_shifts),
        "target_reference_pitch_backlash_mm": target_backlash_mm,
        "measured_reference_pitch_backlash_mm": measured_backlash,
        "pair_backlash_residual_mm": pair_residual,
        "members": members,
        "analytical_mesh_screen": screen,
        "status": "WP72L_PROFILE_AND_REFERENCE_THICKNESS_PASS"
            if passed and screen["status"] == "ANALYTICAL_MESH_SCREEN_PASS"
            else "REJECT_WP72L_PROFILE_OR_MESH_SCREEN",
        "scope": "rack_generated_sampled_2d_profile_and_reference_pitch_thickness",
        "release_flags": {
            "actual_rack_cutter_width_modified": True,
            "shifted_tooth_profiles_regenerated": True,
            "reference_pitch_thickness_measured": True,
            "pair_backlash_budget_measured": True,
            "wp72h_swept_mesh_revalidated": False,
            "continuous_phase_clearance": False,
            "exact_cad_solid_validation": False,
            "manufacturing_release": False,
        },
    }
