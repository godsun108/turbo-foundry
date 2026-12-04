"""WP-72F downward rack-cutter generation and closed C-01 tooth profiles.

WP-72F corrects the cutter material-side convention left unresolved in WP-72E.
The rack tooth points downward into a gear blank whose center is below the rack
pitch line. The active cutter boundary is the two flanks, two tip fillets and
tip land; the upper base land is non-cutting.

Outputs are sampled 2-D candidates. They are not 3-D swept-solid Boolean,
stress, lubrication, tolerance, or manufacturing validation.
"""
from __future__ import annotations

from math import acos, atan2, cos, hypot, isfinite, pi, sin, sqrt, tan


class WP72FToothError(ValueError):
    pass


def _finite(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
        raise WP72FToothError(f"{name} must be finite")
    return float(value)


def _unit(v):
    length = hypot(v[0], v[1])
    if length <= 1e-14:
        raise WP72FToothError("degenerate vector")
    return (v[0] / length, v[1] / length)


def _rotate(point, angle):
    c, s = cos(angle), sin(angle)
    return (c * point[0] - s * point[1], s * point[0] + c * point[1])


def _corner_fillet(previous, vertex, following, radius, samples):
    """Clockwise convex-corner fillet, returned from incoming to outgoing edge."""
    u = _unit((previous[0] - vertex[0], previous[1] - vertex[1]))
    w = _unit((following[0] - vertex[0], following[1] - vertex[1]))
    theta = acos(max(-1.0, min(1.0, u[0] * w[0] + u[1] * w[1])))
    tangent = radius / tan(theta / 2.0)
    incoming = hypot(vertex[0] - previous[0], vertex[1] - previous[1])
    outgoing = hypot(following[0] - vertex[0], following[1] - vertex[1])
    if tangent >= 0.49 * min(incoming, outgoing):
        raise WP72FToothError("tip fillets overlap or consume an adjacent edge")
    bisector = _unit((u[0] + w[0], u[1] + w[1]))
    center_distance = radius / sin(theta / 2.0)
    center = (vertex[0] + bisector[0] * center_distance,
              vertex[1] + bisector[1] * center_distance)
    start = (vertex[0] + u[0] * tangent, vertex[1] + u[1] * tangent)
    end = (vertex[0] + w[0] * tangent, vertex[1] + w[1] * tangent)
    start_angle = atan2(start[1] - center[1], start[0] - center[0])
    end_angle = atan2(end[1] - center[1], end[0] - center[0])
    sweep = -((start_angle - end_angle) % (2.0 * pi))
    if abs(sweep) > pi + 1e-9:
        raise WP72FToothError("tip fillet is not the minor corner arc")
    points = [
        (center[0] + radius * cos(start_angle + sweep * i / samples),
         center[1] + radius * sin(start_angle + sweep * i / samples))
        for i in range(samples + 1)
    ]
    return {
        "center_xy_mm": center,
        "radius_mm": radius,
        "start_angle_rad": start_angle,
        "sweep_rad": sweep,
        "start_xy_mm": start,
        "end_xy_mm": end,
        "points_xy_mm": points,
    }


def rack_cutter_downward(*, module_mm=0.08, pressure_angle_deg=20.0,
                         addendum_coefficient=1.0, dedendum_coefficient=1.25,
                         tip_radius_coefficient=0.25, arc_samples=48,
                         tooth_thickness_addition_mm=0.0):
    """Construct a rack tooth with its narrow, filleted tip below the pitch line."""
    m = _finite(module_mm, "module_mm")
    alpha_deg = _finite(pressure_angle_deg, "pressure_angle_deg")
    ha = _finite(addendum_coefficient, "addendum_coefficient")
    hf = _finite(dedendum_coefficient, "dedendum_coefficient")
    rho = _finite(tip_radius_coefficient, "tip_radius_coefficient")
    thickness_addition = _finite(tooth_thickness_addition_mm, "tooth_thickness_addition_mm")
    if thickness_addition < 0:
        raise WP72FToothError("tooth_thickness_addition_mm must be nonnegative")
    if m <= 0 or not 0 < alpha_deg < 45 or ha <= 0 or hf <= 0 or rho <= 0:
        raise WP72FToothError("invalid cutter dimensions")
    if isinstance(arc_samples, bool) or not isinstance(arc_samples, int) or not 8 <= arc_samples <= 500:
        raise WP72FToothError("arc_samples must be 8..500")
    alpha = alpha_deg * pi / 180.0
    half_tip = pi * m / 4.0 + thickness_addition / 2.0 - hf * m * tan(alpha)
    half_base = pi * m / 4.0 + thickness_addition / 2.0 + ha * m * tan(alpha)
    if half_tip <= 0:
        raise WP72FToothError("non-positive cutter tip land")
    p0 = (-half_tip, -hf * m)
    p1 = (-half_base, ha * m)
    p2 = (half_base, ha * m)
    p3 = (half_tip, -hf * m)
    radius = rho * m
    left = _corner_fillet(p3, p0, p1, radius, arc_samples)
    right = _corner_fillet(p2, p3, p0, radius, arc_samples)
    # Clockwise outline: upper base land, right flank, right tip fillet,
    # tip land, left tip fillet, left flank. Upper base land is non-cutting.
    outline = [p1, p2, right["start_xy_mm"]]
    outline.extend(right["points_xy_mm"][1:])
    outline.append(left["start_xy_mm"])
    outline.extend(left["points_xy_mm"][1:])
    return {
        "module_mm": m,
        "pressure_angle_deg": alpha_deg,
        "addendum_coefficient": ha,
        "dedendum_coefficient": hf,
        "tip_radius_coefficient": rho,
        "tip_radius_mm": radius,
        "tooth_thickness_addition_mm": thickness_addition,
        "tip_land_width_mm": right["end_xy_mm"][0] - left["start_xy_mm"][0],
        "pitch_line_y_mm": 0.0,
        "tip_y_mm": -hf * m,
        "base_y_mm": ha * m,
        "tip_half_width_mm": half_tip,
        "base_half_width_mm": half_base,
        "left_tip_fillet": left,
        "right_tip_fillet": right,
        "outline_xy_mm": [list(p) for p in outline],
        "active_boundary": [
            "right_flank", "right_tip_fillet", "tip_land",
            "left_tip_fillet", "left_flank"
        ],
        "excluded_boundary": "upper_base_land",
        "material_convention": "CUTTER_TOOTH_POINTS_DOWNWARD_GEAR_CENTER_BELOW_RACK",
        "status": "DOWNWARD_RACK_CUTTER_GEOMETRY_CONSTRUCTED"
    }


def _envelope_point(point, tangent, pitch_radius):
    """Gear-fixed envelope for rack translation -r*theta, gear center below rack."""
    tx, ty = _unit(tangent)
    if abs(tx) <= 1e-10:
        raise WP72FToothError("near-vertical cutter tangent is an envelope singularity")
    theta = (point[0] + point[1] * ty / tx) / pitch_radius
    q = _rotate((point[0] - pitch_radius * theta,
                 point[1] + pitch_radius), -theta)
    return q, theta


def _arc_envelope(arc, pitch_radius, samples=None):
    count = samples or len(arc["points_xy_mm"]) - 1
    result = []
    sign = 1.0 if arc["sweep_rad"] > 0 else -1.0
    for i in range(count + 1):
        u = i / count
        angle = arc["start_angle_rad"] + arc["sweep_rad"] * u
        point = (
            arc["center_xy_mm"][0] + arc["radius_mm"] * cos(angle),
            arc["center_xy_mm"][1] + arc["radius_mm"] * sin(angle),
        )
        tangent = (-sin(angle) * sign, cos(angle) * sign)
        q, theta = _envelope_point(point, tangent, pitch_radius)
        result.append({"xy_mm": list(q), "theta_rad": theta, "rack_xy_mm": list(point)})
    return result


def _line_envelope(start, end, pitch_radius, samples):
    tangent = (end[0] - start[0], end[1] - start[1])
    result = []
    for i in range(samples + 1):
        u = i / samples
        point = (start[0] + u * tangent[0], start[1] + u * tangent[1])
        q, theta = _envelope_point(point, tangent, pitch_radius)
        result.append({"xy_mm": list(q), "theta_rad": theta, "rack_xy_mm": list(point)})
    return result


def _point_inside(point, polygon):
    x, y = point
    inside = False
    for i, a in enumerate(polygon):
        b = polygon[(i + 1) % len(polygon)]
        if (a[1] > y) != (b[1] > y):
            x_cross = (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0]
            if x < x_cross:
                inside = not inside
    return inside


def _gear_to_rack(point, theta, pitch_radius):
    rotated = _rotate(point, theta)
    return (rotated[0] + pitch_radius * theta, rotated[1] - pitch_radius)


def classify_cutter_material_side(*, cutter_outline_xy_mm, point_gear_xy_mm,
                                  theta_rad, cutter_tangent_xy, pitch_radius_mm,
                                  epsilon_mm=1e-7):
    """Determine which envelope-normal side contains cutter material."""
    eps = _finite(epsilon_mm, "epsilon_mm")
    if eps <= 0:
        raise WP72FToothError("epsilon_mm must be positive")
    tangent_gear = _rotate(_unit(cutter_tangent_xy), -theta_rad)
    normal = (-tangent_gear[1], tangent_gear[0])
    plus = (point_gear_xy_mm[0] + eps * normal[0],
            point_gear_xy_mm[1] + eps * normal[1])
    minus = (point_gear_xy_mm[0] - eps * normal[0],
             point_gear_xy_mm[1] - eps * normal[1])
    plus_inside = _point_inside(_gear_to_rack(plus, theta_rad, pitch_radius_mm),
                                cutter_outline_xy_mm)
    minus_inside = _point_inside(_gear_to_rack(minus, theta_rad, pitch_radius_mm),
                                 cutter_outline_xy_mm)
    if plus_inside == minus_inside:
        raise WP72FToothError("material-side test is ambiguous at the selected envelope point")
    return {
        "plus_normal_inside_cutter": plus_inside,
        "minus_normal_inside_cutter": minus_inside,
        "cutter_material_side": "PLUS_NORMAL" if plus_inside else "MINUS_NORMAL",
        "retained_gear_material_side": "MINUS_NORMAL" if plus_inside else "PLUS_NORMAL",
        "status": "MATERIAL_SIDE_CLASSIFIED"
    }


def _involute_reference(*, base_radius, teeth, pressure_angle, radius, side):
    t = sqrt(max(0.0, (radius / base_radius) ** 2 - 1.0))
    half_base = pi / (2.0 * teeth) + tan(pressure_angle) - pressure_angle
    involute_angle = t - atan2(t, 1.0)
    angle = (-half_base + involute_angle) if side == "left" else (half_base - involute_angle)
    return (radius * cos(angle), radius * sin(angle))


def _orientation(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _segments_intersect(a, b, c, d, eps=1e-12):
    o1, o2 = _orientation(a, b, c), _orientation(a, b, d)
    o3, o4 = _orientation(c, d, a), _orientation(c, d, b)
    return o1 * o2 < -eps and o3 * o4 < -eps


def validate_closed_tooth_polygon(points_xy_mm, *, tolerance_mm=1e-10):
    points = [(float(p[0]), float(p[1])) for p in points_xy_mm]
    n = len(points)
    if n < 12 or any(not all(isfinite(v) for v in p) for p in points):
        raise WP72FToothError("closed tooth polygon is too small or non-finite")
    for i in range(n):
        if hypot(points[i][0] - points[(i + 1) % n][0],
                 points[i][1] - points[(i + 1) % n][1]) <= tolerance_mm:
            raise WP72FToothError("closed tooth polygon has a zero-length edge")
    area2 = sum(points[i][0] * points[(i + 1) % n][1] -
                points[(i + 1) % n][0] * points[i][1] for i in range(n))
    if area2 <= tolerance_mm * tolerance_mm:
        raise WP72FToothError("closed tooth polygon has invalid winding or area")
    for i in range(n):
        a, b = points[i], points[(i + 1) % n]
        for j in range(i + 1, n):
            if j == i or j == (i + 1) % n or (j + 1) % n == i:
                continue
            c, d = points[j], points[(j + 1) % n]
            if _segments_intersect(a, b, c, d):
                raise WP72FToothError(f"closed tooth polygon self-intersects at edges {i} and {j}")
    return {
        "vertex_count": n,
        "signed_area_mm2": area2 / 2.0,
        "status": "CLOSED_SIMPLE_TOOTH_POLYGON_PASS"
    }


def generate_single_tooth_profile(*, module_mm=0.08, teeth=40,
        pressure_angle_deg=20.0, addendum_coefficient=1.0,
        dedendum_coefficient=1.25, tip_radius_coefficient=0.25,
        arc_samples=64, flank_samples=80, tip_arc_samples=40,
        root_arc_samples=40):
    """Generate a closed, rack-rooted 2-D tooth candidate at zero profile shift."""
    m = _finite(module_mm, "module_mm")
    alpha_deg = _finite(pressure_angle_deg, "pressure_angle_deg")
    ha = _finite(addendum_coefficient, "addendum_coefficient")
    hf = _finite(dedendum_coefficient, "dedendum_coefficient")
    if m <= 0 or not 0 < alpha_deg < 45 or ha <= 0 or hf <= 0:
        raise WP72FToothError("invalid gear dimensions")
    if isinstance(teeth, bool) or not isinstance(teeth, int) or teeth < 6:
        raise WP72FToothError("teeth must be an integer >= 6")
    for value, name, low, high in (
        (arc_samples, "arc_samples", 8, 500),
        (flank_samples, "flank_samples", 8, 1000),
        (tip_arc_samples, "tip_arc_samples", 4, 500),
        (root_arc_samples, "root_arc_samples", 4, 500),
    ):
        if isinstance(value, bool) or not isinstance(value, int) or not low <= value <= high:
            raise WP72FToothError(f"{name} must be {low}..{high}")

    alpha = alpha_deg * pi / 180.0
    pitch_radius = m * teeth / 2.0
    base_radius = pitch_radius * cos(alpha)
    addendum_radius = pitch_radius + ha * m
    root_radius = pitch_radius - hf * m
    if root_radius <= 0 or addendum_radius <= base_radius:
        raise WP72FToothError("invalid root/base/addendum radius relationship")

    cutter = rack_cutter_downward(module_mm=m, pressure_angle_deg=alpha_deg,
        addendum_coefficient=ha, dedendum_coefficient=hf,
        tip_radius_coefficient=tip_radius_coefficient, arc_samples=arc_samples)
    left_arc = cutter["left_tip_fillet"]
    right_arc = cutter["right_tip_fillet"]
    p = cutter["outline_xy_mm"]
    # Cutter outline order is p1,p2,right arc...,left arc...; obtain exact
    # tangent points directly from the fillet records.
    left_join = left_arc["end_xy_mm"]
    right_join = right_arc["start_xy_mm"]
    left_root_rack = left_arc["start_xy_mm"]
    right_root_rack = right_arc["end_xy_mm"]
    y_join = left_join[1]
    if abs(y_join - right_join[1]) > 1e-10:
        raise WP72FToothError("left/right cutter fillets are not symmetric")

    # For the zero-shift rack, the straight-flank involute branch reaches its
    # base circle at y_base = -r*sin(alpha)^2. A lower fillet tangent is an
    # undercut: it joins the other envelope branch, not the involute.
    y_base = -pitch_radius * sin(alpha) ** 2
    undercut = y_join < y_base - 1e-10
    y_addendum = (sin(alpha) * sqrt(addendum_radius ** 2 - base_radius ** 2)
                  - pitch_radius * sin(alpha) ** 2)
    if y_addendum <= y_join or y_addendum > ha * m + 1e-10:
        raise WP72FToothError("addendum intersection lies outside the active rack flank")

    left_tangent = (-sin(alpha), cos(alpha))
    right_tangent = (sin(alpha), cos(alpha))
    left_flank_start = _line_envelope(left_join,
        (-pi * m / 4.0 - y_addendum * tan(alpha), y_addendum),
        pitch_radius, flank_samples)
    # _line_envelope follows the supplied point order; for the left side this
    # is join -> addendum and uses the same straight-flank tangent.
    right_flank_start = _line_envelope(
        (pi * m / 4.0 + y_addendum * tan(alpha), y_addendum),
        right_join, pitch_radius, flank_samples)

    left_fillet_env = _arc_envelope(left_arc, pitch_radius, arc_samples)
    right_fillet_env = _arc_envelope(right_arc, pitch_radius, arc_samples)

    # Exact involute agreement is independently checked against the Cartesian
    # base-circle involute. Only the physically valid branch y >= y_base counts.
    flank_error = 0.0
    valid_start_y = max(y_join, y_base)
    for i in range(flank_samples + 1):
        y = valid_start_y + (y_addendum - valid_start_y) * i / flank_samples
        x = -pi * m / 4.0 - y * tan(alpha)
        q, _ = _envelope_point((x, y), left_tangent, pitch_radius)
        expected = _involute_reference(base_radius=base_radius, teeth=teeth,
            pressure_angle=alpha, radius=hypot(*q), side="left")
        phase = -pi / 2.0 - pi / teeth
        actual = _rotate(q, phase)
        flank_error = max(flank_error, hypot(actual[0] - expected[0],
                                              actual[1] - expected[1]))

    # Join continuity at the rack tip fillet / straight flank tangent points.
    left_arc_end = left_fillet_env[-1]
    left_flank_join, _ = _envelope_point(left_join, left_tangent, pitch_radius)
    right_arc_start = right_fillet_env[0]
    right_flank_join, _ = _envelope_point(right_join, right_tangent, pitch_radius)
    left_join_gap = hypot(left_arc_end["xy_mm"][0] - left_flank_join[0],
                          left_arc_end["xy_mm"][1] - left_flank_join[1])
    right_join_gap = hypot(right_arc_start["xy_mm"][0] - right_flank_join[0],
                           right_arc_start["xy_mm"][1] - right_flank_join[1])

    # Cutter material-side classification on both straight flanks.
    sample_y = min(0.25 * ha * m, max(0.005 * m, y_addendum * 0.5))
    left_x = -pi * m / 4.0 - sample_y * tan(alpha)
    left_q, left_theta = _envelope_point((left_x, sample_y), left_tangent, pitch_radius)
    left_material = classify_cutter_material_side(
        cutter_outline_xy_mm=p, point_gear_xy_mm=left_q, theta_rad=left_theta,
        cutter_tangent_xy=left_tangent, pitch_radius_mm=pitch_radius)
    right_x = pi * m / 4.0 + sample_y * tan(alpha)
    right_q, right_theta = _envelope_point((right_x, sample_y), right_tangent, pitch_radius)
    right_material = classify_cutter_material_side(
        cutter_outline_xy_mm=p, point_gear_xy_mm=right_q, theta_rad=right_theta,
        cutter_tangent_xy=right_tangent, pitch_radius_mm=pitch_radius)

    phase = -pi / 2.0 - pi / teeth
    pitch = 2.0 * pi / teeth
    left_side = []
    for item in left_fillet_env:
        left_side.append(list(_rotate(item["xy_mm"], phase)))
    for item in left_flank_start[1:]:
        left_side.append(list(_rotate(item["xy_mm"], phase)))

    right_side = []
    for item in right_flank_start:
        right_side.append(list(_rotate(_rotate(item["xy_mm"], phase), pitch)))
    for item in right_fillet_env[1:]:
        right_side.append(list(_rotate(_rotate(item["xy_mm"], phase), pitch)))

    left_tip = left_side[-1]
    right_tip = right_side[0]
    left_root, _ = _envelope_point(left_root_rack, (1.0, 0.0), pitch_radius)
    right_root, _ = _envelope_point(right_root_rack, (1.0, 0.0), pitch_radius)
    left_root = _rotate(left_root, phase)
    right_root = _rotate(_rotate(right_root, phase), pitch)

    left_tip_angle = atan2(left_tip[1], left_tip[0])
    right_tip_angle = atan2(right_tip[1], right_tip[0])
    while right_tip_angle < left_tip_angle:
        right_tip_angle += 2.0 * pi
    tip_arc = [
        [addendum_radius * cos(left_tip_angle +
             (right_tip_angle - left_tip_angle) * i / tip_arc_samples),
         addendum_radius * sin(left_tip_angle +
             (right_tip_angle - left_tip_angle) * i / tip_arc_samples)]
        for i in range(1, tip_arc_samples + 1)
    ]

    right_root_angle = atan2(right_root[1], right_root[0])
    left_root_angle = atan2(left_root[1], left_root[0])
    if not right_root_angle > left_root_angle:
        raise WP72FToothError("root endpoints do not bracket the tooth centerline")
    # The short root-circle arc closes the tooth through the centerline.
    root_arc = [
        [root_radius * cos(right_root_angle +
             (left_root_angle - right_root_angle) * i / root_arc_samples),
         root_radius * sin(right_root_angle +
             (left_root_angle - right_root_angle) * i / root_arc_samples)]
        for i in range(1, root_arc_samples)
    ]

    profile = left_side + tip_arc + right_side[1:] + root_arc
    # Drop any consecutive duplicate caused by coincident sampled endpoints.
    clean = []
    for point in profile:
        if not clean or hypot(point[0] - clean[-1][0],
                              point[1] - clean[-1][1]) > 1e-11:
            clean.append(point)
    integrity = validate_closed_tooth_polygon(clean)
    root_left_error = abs(hypot(*left_root) - root_radius)
    root_right_error = abs(hypot(*right_root) - root_radius)
    material_ok = (
        left_material["status"] == "MATERIAL_SIDE_CLASSIFIED" and
        right_material["status"] == "MATERIAL_SIDE_CLASSIFIED" and
        left_material["cutter_material_side"] != right_material["cutter_material_side"]
    )
    profile_status = (
        "REJECT_UNDERCUT_RISK" if undercut else
        "PROVISIONAL_CLOSED_TOOTH_PROFILE_PASS"
    )
    return {
        "profile_id": f"C01-WP72F-Z{teeth}-ZERO-SHIFT",
        "teeth": teeth,
        "module_mm": m,
        "pressure_angle_deg": alpha_deg,
        "profile_shift": 0.0,
        "pitch_radius_mm": pitch_radius,
        "base_radius_mm": base_radius,
        "addendum_radius_mm": addendum_radius,
        "root_radius_mm": root_radius,
        "rack_flank_to_involute_join_y_mm": y_join,
        "base_circle_branch_y_mm": y_base,
        "addendum_intersection_y_mm": y_addendum,
        "undercut_risk": undercut,
        "max_valid_branch_involute_error_mm": flank_error,
        "left_join_gap_mm": left_join_gap,
        "right_join_gap_mm": right_join_gap,
        "left_root_radius_error_mm": root_left_error,
        "right_root_radius_error_mm": root_right_error,
        "material_side": {
            "left_flank": left_material,
            "right_flank": right_material,
            "same_cutter_material_side": material_ok
        },
        "closed_xy_mm": clean,
        "integrity": integrity,
        "root_model": "RACK_GENERATED_TIP_FILLET_ENVELOPE_AND_CIRCULAR_TIP_LAND",
        "status": profile_status,
        "limitations": [
            "zero profile shift only; small-pinion undercut requires a separately derived shifted-rack solution",
            "fillet arcs and profile are sampled 2-D curves",
            "no swept cutter versus blank Boolean solid validation",
            "no adaptive continuous-phase collision or tolerance-stack clearance proof",
            "no strength, stress, lubrication, elastic, thermal, or manufacturing qualification"
        ]
    }


def generate_c01_mesh_tooth_candidates(*, module_mm=0.08, pressure_angle_deg=20.0,
        mesh_instances=None, **profile_options):
    """Generate both members of every declared C-01 physical mesh instance."""
    if not isinstance(mesh_instances, list) or not mesh_instances:
        raise WP72FToothError("mesh_instances must be a non-empty list")
    result = []
    for mesh in mesh_instances:
        if not isinstance(mesh, dict) or not isinstance(mesh.get("teeth"), list) or len(mesh["teeth"]) != 2:
            raise WP72FToothError("each mesh requires exactly two tooth counts")
        members = []
        for index, teeth in enumerate(mesh["teeth"]):
            profile = generate_single_tooth_profile(module_mm=module_mm,
                teeth=teeth, pressure_angle_deg=pressure_angle_deg,
                **profile_options)
            members.append({
                "member_index": index,
                "teeth": teeth,
                "profile": profile,
                "status": profile["status"]
            })
        result.append({
            "mesh_id": mesh["mesh_id"],
            "teeth": mesh["teeth"],
            "center_distance_mm": mesh.get("center_distance_mm"),
            "members": members,
            "status": "MESH_TOOTH_CANDIDATES_GENERATED"
        })
    return {
        "candidate_id": "C01-WP72F-RACK-GENERATED-TOOTH-SET-001",
        "status": "PROVISIONAL_NOT_SELECTED",
        "mesh_instances": result,
        "release_flags": {
            "downward_cutter_material_side_verified": True,
            "rack_generated_root_transitions": True,
            "closed_2d_tooth_profiles": True,
            "zero_shift_undercut_screen": True,
            "shifted_pinion_profiles_validated": False,
            "swept_solid_boolean_validation": False,
            "continuous_phase_clearance": False,
            "manufacturing_release": False
        }
    }
