"""WP-72G shifted rack generation and C-01 pinion recovery screen.

This is a sampled 2-D rack-envelope candidate plus analytical mesh screen.
It is not a swept-solid Boolean, tolerance proof, strength model, or release.
"""
from __future__ import annotations
from math import acos, atan2, cos, hypot, isfinite, pi, sin, sqrt, tan

from c01_wp72f_tooth import rack_cutter_downward, validate_closed_tooth_polygon


class WP72GError(ValueError):
    pass


def _finite(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
        raise WP72GError(f"{name} must be finite")
    return float(value)


def _rotate(p, a):
    c, s = cos(a), sin(a)
    return (c*p[0]-s*p[1], s*p[0]+c*p[1])


def _unit(v):
    n = hypot(v[0], v[1])
    if n <= 1e-14:
        raise WP72GError("degenerate tangent")
    return (v[0]/n, v[1]/n)


def shifted_envelope_point(point_xy_mm, tangent_xy, *, pitch_radius_mm,
                           module_mm, profile_shift):
    """Map a rack point into gear coordinates with a shifted rack datum.

    q = R(-theta) [x-r*theta, y+r+x*m]
    theta = [x + (y+x*m)*ty/tx] / r

    The reference pitch radius and base circle are unchanged. Positive x moves
    the rack datum away from the gear centre and reduces the effective cutter
    penetration at the pinion root.
    """
    r = _finite(pitch_radius_mm, "pitch_radius_mm")
    m = _finite(module_mm, "module_mm")
    xshift = _finite(profile_shift, "profile_shift")
    if r <= 0 or m <= 0:
        raise WP72GError("pitch radius and module must be positive")
    tx, ty = _unit(tangent_xy)
    if abs(tx) <= 1e-10:
        raise WP72GError("near-vertical tangent is an envelope singularity")
    x, y = map(float, point_xy_mm)
    y_effective = y + xshift*m
    theta = (x + y_effective*ty/tx)/r
    q = _rotate((x-r*theta, y+r+xshift*m), -theta)
    return q, theta


def _arc_envelope(arc, *, pitch_radius_mm, module_mm, profile_shift, samples):
    result = []
    sign = 1.0 if arc["sweep_rad"] > 0 else -1.0
    for i in range(samples+1):
        u = i/samples
        a = arc["start_angle_rad"] + arc["sweep_rad"]*u
        p = (arc["center_xy_mm"][0]+arc["radius_mm"]*cos(a),
             arc["center_xy_mm"][1]+arc["radius_mm"]*sin(a))
        tangent = (-sin(a)*sign, cos(a)*sign)
        q, theta = shifted_envelope_point(p, tangent,
            pitch_radius_mm=pitch_radius_mm, module_mm=module_mm,
            profile_shift=profile_shift)
        result.append({"xy_mm": list(q), "theta_rad": theta})
    return result


def _line_envelope(start, end, *, pitch_radius_mm, module_mm,
                   profile_shift, samples):
    tangent = (end[0]-start[0], end[1]-start[1])
    result = []
    for i in range(samples+1):
        u = i/samples
        p = (start[0]+u*tangent[0], start[1]+u*tangent[1])
        q, theta = shifted_envelope_point(p, tangent,
            pitch_radius_mm=pitch_radius_mm, module_mm=module_mm,
            profile_shift=profile_shift)
        result.append({"xy_mm": list(q), "theta_rad": theta})
    return result


def _point_inside(point, polygon):
    x, y = point
    inside = False
    for i, a in enumerate(polygon):
        b = polygon[(i+1) % len(polygon)]
        if (a[1] > y) != (b[1] > y):
            xc = (b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]
            if x < xc:
                inside = not inside
    return inside


def _classify_material_side(outline, q, theta, tangent, r, m, xshift):
    tg = _rotate(_unit(tangent), -theta)
    normal = (-tg[1], tg[0])
    eps = 1e-7
    sides = []
    for sign in (1.0, -1.0):
        p = (q[0]+sign*eps*normal[0], q[1]+sign*eps*normal[1])
        rotated = _rotate(p, theta)
        rack = (rotated[0]+r*theta, rotated[1]-r-xshift*m)
        sides.append(_point_inside(rack, outline))
    if sides[0] == sides[1]:
        raise WP72GError("shifted cutter material-side classification is ambiguous")
    return {
        "cutter_material_side": "PLUS_NORMAL" if sides[0] else "MINUS_NORMAL",
        "retained_gear_material_side": "MINUS_NORMAL" if sides[0] else "PLUS_NORMAL",
        "status": "MATERIAL_SIDE_CLASSIFIED"
    }


def _involute_point(base_radius, radius, half_base_angle, side=-1):
    t = sqrt(max(0.0, (radius/base_radius)**2-1.0))
    inv = t-atan2(t, 1.0)
    angle = side*(half_base_angle-inv)
    return (radius*cos(angle), radius*sin(angle))


def generate_shifted_tooth(*, teeth, profile_shift, module_mm=0.08,
        pressure_angle_deg=20.0, addendum_coefficient=1.0,
        dedendum_coefficient=1.25, tip_radius_coefficient=0.25,
        rack_cutter_tooth_thickness_addition_mm=0.0,
        arc_samples=64, flank_samples=96, tip_arc_samples=48,
        root_arc_samples=48):
    m = _finite(module_mm, "module_mm")
    xshift = _finite(profile_shift, "profile_shift")
    thickness_addition = _finite(rack_cutter_tooth_thickness_addition_mm,
        "rack_cutter_tooth_thickness_addition_mm")
    if thickness_addition < 0:
        raise WP72GError("rack cutter tooth thickness addition must be nonnegative")
    alpha_deg = _finite(pressure_angle_deg, "pressure_angle_deg")
    ha = _finite(addendum_coefficient, "addendum_coefficient")
    hf = _finite(dedendum_coefficient, "dedendum_coefficient")
    if isinstance(teeth, bool) or not isinstance(teeth, int) or teeth < 6:
        raise WP72GError("teeth must be an integer >= 6")
    if m <= 0 or not 0 < alpha_deg < 45 or ha <= 0 or hf <= 0:
        raise WP72GError("invalid gear inputs")
    for n, v, lo, hi in (("arc_samples", arc_samples, 8, 500),
                         ("flank_samples", flank_samples, 8, 1000),
                         ("tip_arc_samples", tip_arc_samples, 4, 500),
                         ("root_arc_samples", root_arc_samples, 4, 500)):
        if isinstance(v, bool) or not isinstance(v, int) or not lo <= v <= hi:
            raise WP72GError(f"{n} must be {lo}..{hi}")

    alpha = alpha_deg*pi/180.0
    r = m*teeth/2.0
    rb = r*cos(alpha)
    ra = r+m*(ha+xshift)
    rf = r-m*(hf-xshift)
    if rf <= 0 or ra <= rb:
        raise WP72GError("shifted root/addendum radii are invalid")

    cutter = rack_cutter_downward(module_mm=m,
        pressure_angle_deg=alpha_deg, addendum_coefficient=ha,
        dedendum_coefficient=hf, tip_radius_coefficient=tip_radius_coefficient,
        arc_samples=arc_samples,
        tooth_thickness_addition_mm=thickness_addition)
    left_arc, right_arc = cutter["left_tip_fillet"], cutter["right_tip_fillet"]
    outline = cutter["outline_xy_mm"]
    left_join, right_join = left_arc["end_xy_mm"], right_arc["start_xy_mm"]
    left_root_rack, right_root_rack = left_arc["start_xy_mm"], right_arc["end_xy_mm"]
    y_join = left_join[1]
    if abs(y_join-right_join[1]) > 1e-10:
        raise WP72GError("cutter fillets are not symmetric")

    # The shifted rack datum changes the base-branch coordinate, not rb.
    y_base = -r*sin(alpha)**2-xshift*m
    y_add = sin(alpha)*sqrt(ra*ra-rb*rb)-r*sin(alpha)**2-xshift*m
    undercut = y_join < y_base-1e-10
    if y_add <= y_join or y_add > ha*m+1e-9:
        raise WP72GError("shifted addendum intersection is outside the active rack flank")

    lt, rt = (-sin(alpha), cos(alpha)), (sin(alpha), cos(alpha))
    left_flank = _line_envelope(left_join,
        (-pi*m/4.0-thickness_addition/2.0-y_add*tan(alpha), y_add),
        pitch_radius_mm=r, module_mm=m, profile_shift=xshift,
        samples=flank_samples)
    right_flank = _line_envelope(
        (pi*m/4.0+thickness_addition/2.0+y_add*tan(alpha), y_add), right_join,
        pitch_radius_mm=r, module_mm=m, profile_shift=xshift,
        samples=flank_samples)
    left_root_env = _arc_envelope(left_arc, pitch_radius_mm=r,
        module_mm=m, profile_shift=xshift, samples=arc_samples)
    right_root_env = _arc_envelope(right_arc, pitch_radius_mm=r,
        module_mm=m, profile_shift=xshift, samples=arc_samples)

    # Independently compare the transformed straight rack flank with the
    # Cartesian involute using the shifted base-circle phase/tooth thickness.
    half_base = (pi/(2.0*teeth)+2.0*xshift*tan(alpha)/teeth
                 - thickness_addition/(m*teeth)+tan(alpha)-alpha)
    phase = -pi/2.0-pi/teeth  # shift is carried by the involute base-flank angle
    max_error = 0.0
    valid_start = max(y_join, y_base)
    for i in range(flank_samples+1):
        y = valid_start+(y_add-valid_start)*i/flank_samples
        x = -pi*m/4.0-thickness_addition/2.0-y*tan(alpha)
        q, _ = shifted_envelope_point((x, y), lt, pitch_radius_mm=r,
            module_mm=m, profile_shift=xshift)
        actual = _rotate(q, phase)
        expected = _involute_point(rb, hypot(*q), half_base, side=-1)
        max_error = max(max_error, hypot(actual[0]-expected[0], actual[1]-expected[1]))

    # The exact same rack point must be returned by the root-arc and flank maps.
    left_flank_join, _ = shifted_envelope_point(left_join, lt,
        pitch_radius_mm=r, module_mm=m, profile_shift=xshift)
    right_flank_join, _ = shifted_envelope_point(right_join, rt,
        pitch_radius_mm=r, module_mm=m, profile_shift=xshift)
    left_join_gap = hypot(left_root_env[-1]["xy_mm"][0]-left_flank_join[0],
                          left_root_env[-1]["xy_mm"][1]-left_flank_join[1])
    right_join_gap = hypot(right_root_env[0]["xy_mm"][0]-right_flank_join[0],
                           right_root_env[0]["xy_mm"][1]-right_flank_join[1])

    # Material side is classified independently on both generated flanks.
    sample_y = min(0.25*ha*m, max(0.005*m, y_add*0.5))
    lx = -pi*m/4.0-thickness_addition/2.0-sample_y*tan(alpha)
    lq, ltheta = shifted_envelope_point((lx, sample_y), lt,
        pitch_radius_mm=r, module_mm=m, profile_shift=xshift)
    rx = pi*m/4.0+thickness_addition/2.0+sample_y*tan(alpha)
    rq, rtheta = shifted_envelope_point((rx, sample_y), rt,
        pitch_radius_mm=r, module_mm=m, profile_shift=xshift)
    lm = _classify_material_side(outline, lq, ltheta, lt, r, m, xshift)
    rm = _classify_material_side(outline, rq, rtheta, rt, r, m, xshift)
    material_opposed = lm["cutter_material_side"] != rm["cutter_material_side"]

    left_side = [_rotate(item["xy_mm"], phase) for item in left_root_env]
    left_side += [_rotate(item["xy_mm"], phase) for item in left_flank[1:]]
    right_side = [_rotate(_rotate(item["xy_mm"], phase), 2*pi/teeth)
                  for item in right_flank]
    right_side += [_rotate(_rotate(item["xy_mm"], phase), 2*pi/teeth)
                   for item in right_root_env[1:]]
    left_tip, right_tip = left_side[-1], right_side[0]
    la = atan2(left_tip[1], left_tip[0])
    ra_angle = atan2(right_tip[1], right_tip[0])
    while ra_angle < la:
        ra_angle += 2*pi
    tip_arc = [[ra*cos(la+(ra_angle-la)*i/tip_arc_samples),
                ra*sin(la+(ra_angle-la)*i/tip_arc_samples)]
               for i in range(1, tip_arc_samples+1)]

    left_root, _ = shifted_envelope_point(left_root_rack, (1.0, 0.0),
        pitch_radius_mm=r, module_mm=m, profile_shift=xshift)
    right_root, _ = shifted_envelope_point(right_root_rack, (1.0, 0.0),
        pitch_radius_mm=r, module_mm=m, profile_shift=xshift)
    left_root, right_root = _rotate(left_root, phase), _rotate(
        _rotate(right_root, phase), 2*pi/teeth)
    right_a, left_a = atan2(right_root[1], right_root[0]), atan2(left_root[1], left_root[0])
    if not right_a > left_a:
        raise WP72GError("root endpoints do not bracket the tooth centreline")
    root_arc = [[rf*cos(right_a+(left_a-right_a)*i/root_arc_samples),
                 rf*sin(right_a+(left_a-right_a)*i/root_arc_samples)]
                for i in range(1, root_arc_samples)]
    profile = left_side+tip_arc+right_side[1:]+root_arc
    clean = []
    for p in profile:
        if not clean or hypot(p[0]-clean[-1][0], p[1]-clean[-1][1]) > 1e-11:
            clean.append(p)
    integrity = validate_closed_tooth_polygon(clean)
    root_err = max(abs(hypot(*left_root)-rf), abs(hypot(*right_root)-rf))
    passed = (not undercut and max_error < 1e-8 and
              left_join_gap < 1e-9 and right_join_gap < 1e-9 and
              root_err < 1e-9 and material_opposed and
              integrity["status"] == "CLOSED_SIMPLE_TOOTH_POLYGON_PASS")
    return {
        "profile_id": f"C01-WP72G-Z{teeth}-X{xshift:+.3f}",
        "teeth": teeth, "module_mm": m, "pressure_angle_deg": alpha_deg,
        "profile_shift": xshift,
        "involute_half_base_angle_rad": half_base,
        "rack_cutter_tooth_thickness_addition_mm": thickness_addition,
        "pitch_radius_mm": r, "base_radius_mm": rb,
        "addendum_radius_mm": ra, "root_radius_mm": rf,
        "rack_fillet_join_y_mm": y_join, "base_branch_y_mm": y_base,
        "minimum_shift_for_fillet_branch": (y_base+xshift*m-y_join)/m,
        "undercut_risk": undercut,
        "max_involute_error_mm": max_error,
        "left_join_gap_mm": left_join_gap, "right_join_gap_mm": right_join_gap,
        "root_radius_error_mm": root_err, "material_side_opposed": material_opposed,
        "closed_xy_mm": clean, "integrity": integrity,
        "status": "SHIFTED_PROFILE_2D_SCREEN_PASS" if passed else "REJECT_SHIFTED_PROFILE_SCREEN",
        "limitations": ["sampled 2-D rack envelope only",
            "no swept cutter/blank Boolean or exact solid contact",
            "mesh screen does not prove continuous tooth-body clearance",
            "no tolerance stack, stress, wear, lubrication, or manufacturing qualification"]
    }


def screen_shifted_mesh(*, teeth, shifts, module_mm=0.08,
                        center_distance_mm=None, pressure_angle_deg=20.0):
    if not isinstance(teeth, (list, tuple)) or len(teeth) != 2:
        raise WP72GError("teeth must contain two members")
    if not isinstance(shifts, (list, tuple)) or len(shifts) != 2:
        raise WP72GError("shifts must contain two member shifts")
    z1, z2 = teeth
    x1, x2 = (_finite(shifts[0], "shift_1"), _finite(shifts[1], "shift_2"))
    if any(isinstance(z, bool) or not isinstance(z, int) or z < 6 for z in teeth):
        raise WP72GError("tooth counts must be integers >= 6")
    m = _finite(module_mm, "module_mm")
    alpha = _finite(pressure_angle_deg, "pressure_angle_deg")*pi/180.0
    if m <= 0 or not 0 < alpha < pi/4:
        raise WP72GError("invalid mesh dimensions")
    r1, r2 = m*z1/2.0, m*z2/2.0
    centre = (r1+r2) if center_distance_mm is None else _finite(
        center_distance_mm, "center_distance_mm")
    if centre <= 0 or abs((x1+x2)) > 1e-10:
        raise WP72GError("nominal-centre candidate requires profile shifts summing to zero")
    rb1, rb2 = r1*cos(alpha), r2*cos(alpha)
    ra1, ra2 = r1+m*(1+x1), r2+m*(1+x2)
    rf1, rf2 = r1-m*(1.25-x1), r2-m*(1.25-x2)
    if min(ra1-rb1, ra2-rb2, rf1, rf2) <= 0 or centre <= rb1+rb2:
        raise WP72GError("invalid addendum/base/root geometry")
    alpha_w = acos((rb1+rb2)/centre)
    base_pitch = pi*m*cos(alpha)
    approach = sqrt(ra2*ra2-rb2*rb2)-rb2*tan(alpha_w)
    recess = sqrt(ra1*ra1-rb1*rb1)-rb1*tan(alpha_w)
    contact_ratio = (approach+recess)/base_pitch
    clearances = (centre-ra1-rf2, centre-ra2-rf1)
    passed = approach > 0 and recess > 0 and contact_ratio > 1.0 and min(clearances) > 0
    return {
        "teeth": [z1, z2], "profile_shifts": [x1, x2],
        "center_distance_mm": centre, "working_pressure_angle_deg": alpha_w*180/pi,
        "path_approach_mm": approach, "path_recess_mm": recess,
        "transverse_contact_ratio": contact_ratio,
        "tip_to_mate_root_clearance_mm": list(clearances),
        "status": "ANALYTICAL_MESH_SCREEN_PASS" if passed else "REJECT_MESH_SCREEN",
        "scope": "line_of_action_and_radial_tip_root_screen_only"
    }


def generate_c01_shifted_candidates():
    meshes = [
        {"mesh_id":"MESH-10-60-A","teeth":[10,60],"shifts":[0.55,-0.55],"center_distance_mm":2.8},
        {"mesh_id":"MESH-12-60","teeth":[12,60],"shifts":[0.45,-0.45],"center_distance_mm":2.88},
        {"mesh_id":"MESH-10-40","teeth":[10,40],"shifts":[0.55,-0.55],"center_distance_mm":2.0},
        {"mesh_id":"MESH-10-60-B","teeth":[10,60],"shifts":[0.55,-0.55],"center_distance_mm":2.8},
    ]
    profiles, mesh_results = {}, []
    for mesh in meshes:
        pair_profiles = []
        for z, xshift in zip(mesh["teeth"], mesh["shifts"]):
            key = (z, xshift)
            if key not in profiles:
                profiles[key] = generate_shifted_tooth(teeth=z, profile_shift=xshift)
            pair_profiles.append(profiles[key])
        screen = screen_shifted_mesh(teeth=mesh["teeth"], shifts=mesh["shifts"],
            center_distance_mm=mesh["center_distance_mm"])
        mesh_results.append({"mesh_id":mesh["mesh_id"], "members":pair_profiles,
            "mesh_screen":screen,
            "status":"PASS" if all(p["status"]=="SHIFTED_PROFILE_2D_SCREEN_PASS"
                for p in pair_profiles) and screen["status"]=="ANALYTICAL_MESH_SCREEN_PASS"
                else "REJECT"})
    return {
        "candidate_id":"C01-WP72G-SHIFTED-RACK-GENERATION-001",
        "status":"PROVISIONAL_NOT_SELECTED",
        "profile_shift_basis":"zero_sum_pair_allocation; pinions +0.55/+0.45; mating wheels opposite",
        "unique_profiles":list(profiles.values()), "mesh_instances":mesh_results,
        "release_flags":{"shifted_2d_profiles_screened":True,
            "base_circle_preserved":True,"root_flank_join_tested":True,
            "analytical_mesh_screen":True,"swept_solid_boolean":False,
            "continuous_phase_body_clearance":False,"tolerance_stack":False,
            "manufacturing_release":False}
    }
