"""WP-72A: rounded rack-cutter geometry and explicit backlash tolerance stack.

The rounded polygon is a true circular-fillet construction for the declared
2-D rack tooth polygon. It is NOT the rolling-envelope gear profile. The
backlash stack is a transparent transverse-plane tolerance budget, not a
measured or supplier-qualified value. Tooth-body swept collision remains open.
"""
from __future__ import annotations
from math import atan2, cos, hypot, pi, sin, sqrt, tan
from typing import Sequence


class WP72AGeometryError(ValueError):
    pass


def _cross(a, b):
    return a[0]*b[1] - a[1]*b[0]


def _unit(v):
    n = hypot(v[0], v[1])
    if n <= 1e-15:
        raise WP72AGeometryError("duplicate or degenerate polygon vertex")
    return (v[0]/n, v[1]/n)


def rounded_polygon(points: Sequence[Sequence[float]], radius: float,
                    samples_per_corner: int = 8) -> dict:
    """Fillet every convex polygon corner with tangent circular arcs.

    Input polygon must be simple and consistently ordered. Radius is the
    actual geometric radius in the same units as the vertices. Concave
    corners, self-intersections, and overlapping fillets fail closed.
    """
    if len(points) < 3:
        raise WP72AGeometryError("polygon needs at least three vertices")
    if isinstance(radius, bool) or not isinstance(radius, (int, float)) or radius < 0:
        raise WP72AGeometryError("radius must be finite and non-negative")
    if isinstance(samples_per_corner, bool) or not isinstance(samples_per_corner, int) or not 2 <= samples_per_corner <= 100:
        raise WP72AGeometryError("samples_per_corner must be 2..100")
    p = [(float(q[0]), float(q[1])) for q in points]
    if any(not all(map(lambda x: abs(x) < float("inf"), q)) for q in p):
        raise WP72AGeometryError("polygon coordinates must be finite")
    area2 = sum(_cross(p[i], p[(i+1) % len(p)]) for i in range(len(p)))
    if abs(area2) < 1e-14:
        raise WP72AGeometryError("polygon area is zero")
    orientation = 1 if area2 > 0 else -1
    if radius == 0:
        return {"vertices_xy": [list(q) for q in p], "fillet_count": 0,
                "radius": 0.0, "status": "SHARP_POLYGON"}
    corners = []
    for i, v in enumerate(p):
        prev, nxt = p[(i-1) % len(p)], p[(i+1) % len(p)]
        u, w = _unit((prev[0]-v[0], prev[1]-v[1])), _unit((nxt[0]-v[0], nxt[1]-v[1]))
        dot = max(-1.0, min(1.0, u[0]*w[0]+u[1]*w[1]))
        theta = __import__("math").acos(dot)
        turn = _cross((v[0]-prev[0], v[1]-prev[1]), (nxt[0]-v[0], nxt[1]-v[1]))
        if turn*orientation <= 1e-12:
            raise WP72AGeometryError("only strictly convex corners are supported")
        tangent = radius / tan(theta/2)
        edge_prev = hypot(v[0]-prev[0], v[1]-prev[1])
        edge_next = hypot(nxt[0]-v[0], nxt[1]-v[1])
        if tangent >= min(edge_prev, edge_next)*0.49:
            raise WP72AGeometryError("fillets overlap or consume an adjacent edge")
        bis = _unit((u[0]+w[0], u[1]+w[1]))
        center_dist = radius/sin(theta/2)
        center = (v[0]+bis[0]*center_dist, v[1]+bis[1]*center_dist)
        start = (v[0]+u[0]*tangent, v[1]+u[1]*tangent)
        end = (v[0]+w[0]*tangent, v[1]+w[1]*tangent)
        a0 = atan2(start[1]-center[1], start[0]-center[0])
        a1 = atan2(end[1]-center[1], end[0]-center[0])
        direction = orientation
        sweep = (a1-a0) % (2*pi) if direction > 0 else -((a0-a1) % (2*pi))
        if abs(sweep) > pi+1e-9:
            raise WP72AGeometryError("fillet arc is not the minor corner arc")
        arc = [[center[0]+radius*cos(a0+sweep*j/samples_per_corner),
                center[1]+radius*sin(a0+sweep*j/samples_per_corner)]
               for j in range(samples_per_corner+1)]
        corners.append((start, end, arc, tangent))
    result = []
    for i, (_, _, arc, _) in enumerate(corners):
        # Arc at vertex i starts on edge from vertex i-1; it is followed by
        # the straight segment to the next vertex's incoming tangent.
        result.extend(arc[:-1])
        next_start = corners[(i+1) % len(corners)][0]
        result.append(list(next_start))
    # Remove consecutive duplicate points introduced by zero-length segments.
    clean=[]
    for q in result:
        if not clean or hypot(q[0]-clean[-1][0], q[1]-clean[-1][1]) > 1e-12:
            clean.append(q)
    return {"vertices_xy": clean, "fillet_count": len(corners),
            "radius": float(radius), "samples_per_corner": samples_per_corner,
            "status": "CIRCULAR_CORNER_FILLETS_CONSTRUCTED",
            "construction": "TANGENT_CIRCULAR_ARCS_ON_DECLARED_CONVEX_POLYGON"}


def rack_cutter_with_fillet(*, module_mm: float, pressure_angle_deg: float = 20.0,
                            addendum_coefficient: float = 1.0,
                            dedendum_coefficient: float = 1.25,
                            tip_radius_coefficient: float = 0.25,
                            samples_per_corner: int = 8) -> dict:
    from c01_wp72_rack import rack_cutter
    raw = rack_cutter(module_mm=module_mm, pressure_angle_deg=pressure_angle_deg,
                      addendum_coefficient=addendum_coefficient,
                      dedendum_coefficient=dedendum_coefficient,
                      tip_radius_coefficient=0.0)
    radius = float(tip_radius_coefficient)*float(module_mm)
    fillet = rounded_polygon(raw["outline_xy_mm"], radius, samples_per_corner)
    raw.update({"corner_radius_mm": radius, "filleted_outline_xy_mm": fillet["vertices_xy"],
                "fillet_count": fillet["fillet_count"],
                "corner_arc_status": fillet["status"],
                "outline_status": "ROUNDED_RACK_TOOTH_CUTTER_POLYGON"})
    return raw


def backlash_tolerance_stack(*, nominal_backlash_mm: float, pressure_angle_deg: float,
                             gear_a_tooth_thickness_tol_mm: float,
                             gear_b_tooth_thickness_tol_mm: float,
                             center_distance_tol_mm: float,
                             gear_a_radial_runout_mm: float,
                             gear_b_radial_runout_mm: float,
                             cumulative_pitch_tol_mm: float = 0.0) -> dict:
    """Calculate worst-case and RSS transverse backlash bands.

    All tolerances are positive half-widths. Tooth-thickness, runout,
    center-distance and cumulative-pitch contributions are kept separate.
    Center-distance and radial-runout terms use 2*tan(alpha)*radial error.
    This is a first-order rigid-geometry budget, not a standards certification.
    """
    vals = [nominal_backlash_mm, pressure_angle_deg, gear_a_tooth_thickness_tol_mm,
            gear_b_tooth_thickness_tol_mm, center_distance_tol_mm,
            gear_a_radial_runout_mm, gear_b_radial_runout_mm, cumulative_pitch_tol_mm]
    if any(isinstance(v, bool) or not isinstance(v, (int,float)) or not abs(v) < float("inf") for v in vals):
        raise WP72AGeometryError("all stack inputs must be finite numbers")
    if nominal_backlash_mm < 0 or not 0 < pressure_angle_deg < 45 or any(v < 0 for v in vals[2:]):
        raise WP72AGeometryError("invalid backlash or tolerance input")
    k = 2*tan(pressure_angle_deg*pi/180)
    terms = {
        "gear_a_tooth_thickness_mm": gear_a_tooth_thickness_tol_mm,
        "gear_b_tooth_thickness_mm": gear_b_tooth_thickness_tol_mm,
        "center_distance_effect_mm": k*center_distance_tol_mm,
        "gear_a_radial_runout_effect_mm": k*gear_a_radial_runout_mm,
        "gear_b_radial_runout_effect_mm": k*gear_b_radial_runout_mm,
        "cumulative_pitch_effect_mm": cumulative_pitch_tol_mm,
    }
    worst = sum(terms.values())
    rss = sqrt(sum(v*v for v in terms.values()))
    return {
        "nominal_transverse_backlash_mm": nominal_backlash_mm,
        "tolerance_contributions_mm": terms,
        "worst_case_total_half_width_mm": worst,
        "worst_case_backlash_min_mm": nominal_backlash_mm-worst,
        "worst_case_backlash_max_mm": nominal_backlash_mm+worst,
        "rss_total_half_width_mm": rss,
        "rss_backlash_min_mm": nominal_backlash_mm-rss,
        "rss_backlash_max_mm": nominal_backlash_mm+rss,
        "status": "REJECT_NEGATIVE_WORST_CASE_BACKLASH" if nominal_backlash_mm-worst < 0 else "BUDGET_CALCULATED_NOT_QUALIFIED",
        "method": "FIRST_ORDER_TRANSVERSE_RIGID_GEOMETRY",
        "limitations": ["tolerances are input assumptions, not supplier capability",
                       "RSS assumes independent centered distributions",
                       "thermal, elastic, wear and lubrication effects excluded"],
    }
