"""WP-72H sampled swept tooth-body clearance and tolerance screen.

Uses WP-72G generated single-tooth polygons, replicated around each gear.
This is a deterministic 2-D polygonal collision screen, NOT an exact CAD
Boolean, continuous mathematical proof, 3-D solid model, or release.
"""
from __future__ import annotations

from bisect import bisect_left, bisect_right
from math import cos, hypot, isfinite, pi, sin

from c01_wp72g_shifted_rack import (
    WP72GError, generate_shifted_tooth, screen_shifted_mesh,
)


class WP72HError(ValueError):
    pass


def _finite(v, name):
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not isfinite(v):
        raise WP72HError(f"{name} must be finite")
    return float(v)


def _rotate(p, a):
    c, s = cos(a), sin(a)
    return (c*p[0]-s*p[1], s*p[0]+c*p[1])


def _transform(poly, angle, offset=(0.0, 0.0)):
    ox, oy = offset
    return [(x+ox, y+oy) for x, y in (_rotate(p, angle) for p in poly)]


def _bounds(poly):
    xs = [p[0] for p in poly]
    ys = [p[1] for p in poly]
    return min(xs), min(ys), max(xs), max(ys)


def _box_gap(a, b):
    dx = max(0.0, a[0]-b[2], b[0]-a[2])
    dy = max(0.0, a[1]-b[3], b[1]-a[3])
    return hypot(dx, dy)


def _cross(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def _on_segment(a, b, p, tol=1e-12):
    return (min(a[0], b[0])-tol <= p[0] <= max(a[0], b[0])+tol
        and min(a[1], b[1])-tol <= p[1] <= max(a[1], b[1])+tol
        and abs(_cross(a, b, p)) <= tol)


def _segments_intersect(a, b, c, d, tol=1e-12):
    o1, o2 = _cross(a, b, c), _cross(a, b, d)
    o3, o4 = _cross(c, d, a), _cross(c, d, b)
    if ((o1 > tol and o2 < -tol) or (o1 < -tol and o2 > tol)) and (
        (o3 > tol and o4 < -tol) or (o3 < -tol and o4 > tol)
    ):
        return True
    return ((_on_segment(a, b, c, tol) if abs(o1) <= tol else False)
        or (_on_segment(a, b, d, tol) if abs(o2) <= tol else False)
        or (_on_segment(c, d, a, tol) if abs(o3) <= tol else False)
        or (_on_segment(c, d, b, tol) if abs(o4) <= tol else False))


def _inside(p, poly):
    x, y = p
    inside = False
    for i, a in enumerate(poly):
        b = poly[(i+1) % len(poly)]
        if _on_segment(a, b, p):
            return True
        if (a[1] > y) != (b[1] > y):
            xhit = (b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]
            if x < xhit:
                inside = not inside
    return inside


def _point_segment_distance(p, a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]
    den = dx*dx+dy*dy
    if den <= 1e-30:
        return hypot(p[0]-a[0], p[1]-a[1])
    t = max(0.0, min(1.0, ((p[0]-a[0])*dx+(p[1]-a[1])*dy)/den))
    q = (a[0]+t*dx, a[1]+t*dy)
    return hypot(p[0]-q[0], p[1]-q[1])


def _polygon_relation(a, b, *, distance_limit=float("inf")):
    """Return overlap and minimum boundary gap using x-sorted edge pruning."""
    if _inside(a[0], b) or _inside(b[0], a):
        return True, 0.0
    ba, bb = _bounds(a), _bounds(b)
    lower = _box_gap(ba, bb)
    if lower > distance_limit:
        return False, lower

    # Build a compact x-sorted edge index for polygon B. A global maximum
    # edge span makes the bisected window conservative: no edge capable of
    # approaching the current A edge can be omitted.
    edges_b = []
    max_dx = 0.0
    for j, p in enumerate(b):
        q = b[(j+1) % len(b)]
        box = (min(p[0], q[0]), min(p[1], q[1]),
               max(p[0], q[0]), max(p[1], q[1]))
        max_dx = max(max_dx, box[2]-box[0])
        edges_b.append((box[0], box, p, q))
    edges_b.sort(key=lambda item: item[0])
    min_xs = [item[0] for item in edges_b]

    # A finite initial upper bound turns the sorted x-window into a narrow
    # candidate set. Any true intersection remains inside that window.
    best = min(_point_segment_distance(a[0], p, q)
               for _, _, p, q in edges_b)
    best = min(best, min(_point_segment_distance(b[0], a[i],
               a[(i+1) % len(a)]) for i in range(len(a))))

    for i, p in enumerate(a):
        q = a[(i+1) % len(a)]
        aminx, amaxx = min(p[0], q[0]), max(p[0], q[0])
        aminy, amaxy = min(p[1], q[1]), max(p[1], q[1])
        first = bisect_left(min_xs, aminx-best-max_dx)
        last = bisect_right(min_xs, amaxx+best)
        for _, box, r, s in edges_b[first:last]:
            if box[2] < aminx-best or box[1] > amaxy+best or box[3] < aminy-best:
                continue
            if _segments_intersect(p, q, r, s):
                return True, 0.0
            edge_gap = _box_gap((aminx, aminy, amaxx, amaxy), box)
            if edge_gap > best:
                continue
            best = min(best, _point_segment_distance(p, r, s),
                       _point_segment_distance(q, r, s),
                       _point_segment_distance(r, p, q),
                       _point_segment_distance(s, p, q))
    return False, best

def _polygon_centroid(poly):
    area2 = 0.0
    cx = cy = 0.0
    for i, p in enumerate(poly):
        q = poly[(i+1) % len(poly)]
        cross = p[0]*q[1]-q[0]*p[1]
        area2 += cross
        cx += (p[0]+q[0])*cross
        cy += (p[1]+q[1])*cross
    if abs(area2) <= 1e-20:
        raise WP72HError("tooth polygon has zero signed area")
    return cx/(3.0*area2), cy/(3.0*area2)


def _contacting_tooth_polygons(profile, teeth, angle, center):
    """Return three adjacent tooth solids straddling the line of centres.

    WP-72G applies its phase correction in the generated profile itself:
    the single-tooth polygon is centred on +X (angle 0), not -Y. Gear-1
    therefore needs no additional quarter-turn. Gear-2 is rotated to -X
    with half-pitch gap phasing.
    """
    base = 0.0 if center == 0 else (pi+pi/teeth)
    pitch = 2.0*pi/teeth
    return [
        _transform(profile, base+angle+k*pitch,
                   (0.0, 0.0) if center == 0 else (center, 0.0))
        for k in (-1, 0, 1)
    ]


def _sweep_once(*, teeth, shifts, center_distance_mm, module_mm,
                phase_samples, clearance_floor_mm, profile_additions_mm=(0.0, 0.0)):
    z1, z2 = teeth
    x1, x2 = shifts
    add1, add2 = profile_additions_mm
    p1 = generate_shifted_tooth(teeth=z1, profile_shift=x1, module_mm=module_mm,
        rack_cutter_tooth_thickness_addition_mm=add1)
    p2 = generate_shifted_tooth(teeth=z2, profile_shift=x2, module_mm=module_mm,
        rack_cutter_tooth_thickness_addition_mm=add2)
    if p1["status"] != "SHIFTED_PROFILE_2D_SCREEN_PASS" or p2["status"] != "SHIFTED_PROFILE_2D_SCREEN_PASS":
        raise WP72HError("input profile failed WP-72G; swept test is fail-closed")
    poly1, poly2 = p1["closed_xy_mm"], p2["closed_xy_mm"]
    min_gap = float("inf")
    min_phase = None
    collision_count = 0
    evaluated_pairs = 0
    phase_step = (2.0*pi/z1)/phase_samples

    for step in range(phase_samples+1):
        phi = (2.0*pi/z1)*step/phase_samples
        gear1 = _contacting_tooth_polygons(poly1, z1, phi, 0.0)
        gear2 = _contacting_tooth_polygons(poly2, z2, -phi*z1/z2,
                                            center_distance_mm)
        boxes1 = [_bounds(p) for p in gear1]
        boxes2 = [_bounds(p) for p in gear2]
        candidates = []
        for i, a in enumerate(gear1):
            for j, b in enumerate(gear2):
                lower = _box_gap(boxes1[i], boxes2[j])
                if lower <= min_gap:
                    candidates.append((lower, i, j))
        candidates.sort()
        for lower, i, j in candidates:
            if lower > min_gap:
                continue
            overlap, gap = _polygon_relation(gear1[i], gear2[j],
                distance_limit=min_gap)
            evaluated_pairs += 1
            if overlap:
                collision_count += 1
                return {
                    "status": "SWEPT_TOOTH_BODY_INTERFERENCE",
                    "interference": True, "minimum_boundary_gap_mm": 0.0,
                    "phase_rad": phi, "phase_index": step,
                    "collision_pair": [i, j], "collision_count": collision_count,
                    "evaluated_polygon_pairs": evaluated_pairs,
                    "phase_samples": phase_samples,
                    "phase_step_deg": phase_step*180.0/pi,
                }
            if gap < min_gap:
                min_gap, min_phase = gap, phi

    status = "SWEPT_CLEARANCE_SCREEN_PASS"
    if min_gap < clearance_floor_mm:
        status = "CLEARANCE_BELOW_FLOOR"
    return {
        "status": status, "interference": False,
        "minimum_boundary_gap_mm": min_gap,
        "minimum_gap_phase_rad": min_phase,
        "phase_samples": phase_samples,
        "phase_step_deg": phase_step*180.0/pi,
        "evaluated_polygon_pairs": evaluated_pairs,
        "collision_count": collision_count,
    }


def screen_mesh_swept_clearance(*, teeth, shifts, center_distance_mm,
        module_mm=0.08, phase_samples=72, clearance_floor_mm=0.0,
        profile_additions_mm=(0.0, 0.0)):
    if not isinstance(teeth, (tuple, list)) or len(teeth) != 2:
        raise WP72HError("teeth must contain two members")
    if not isinstance(shifts, (tuple, list)) or len(shifts) != 2:
        raise WP72HError("shifts must contain two members")
    if any(isinstance(z, bool) or not isinstance(z, int) or z < 6 for z in teeth):
        raise WP72HError("tooth counts must be integers >= 6")
    x1, x2 = (_finite(shifts[0], "shift_1"), _finite(shifts[1], "shift_2"))
    centre = _finite(center_distance_mm, "center_distance_mm")
    module = _finite(module_mm, "module_mm")
    floor = _finite(clearance_floor_mm, "clearance_floor_mm")
    if module <= 0 or centre <= 0 or floor < 0:
        raise WP72HError("module/centre must be positive and clearance floor nonnegative")
    if abs(x1+x2) > 1e-10:
        raise WP72HError("WP-72H nominal-centre sweep requires zero-sum shifts")
    if not isinstance(profile_additions_mm, (tuple, list)) or len(profile_additions_mm) != 2:
        raise WP72HError("profile_additions_mm must contain two cutter-width additions")
    additions = tuple(_finite(v, "profile_addition_mm") for v in profile_additions_mm)
    if any(v < 0 for v in additions):
        raise WP72HError("profile additions must be nonnegative")
    if isinstance(phase_samples, bool) or not isinstance(phase_samples, int) or not 12 <= phase_samples <= 720:
        raise WP72HError("phase_samples must be 12..720")

    analytical = screen_shifted_mesh(teeth=teeth, shifts=shifts,
        center_distance_mm=centre, module_mm=module)
    if analytical["status"] != "ANALYTICAL_MESH_SCREEN_PASS":
        raise WP72HError("analytical WP-72G mesh screen failed; swept screen not run")
    return {
        "teeth": list(teeth), "profile_shifts": [x1, x2],
        "center_distance_mm": centre,
        "analytical_mesh_screen": analytical,
        "rack_cutter_tooth_thickness_additions_mm": list(additions),
        "sweep": _sweep_once(teeth=teeth, shifts=(x1, x2),
            center_distance_mm=centre, module_mm=module,
            phase_samples=phase_samples, clearance_floor_mm=floor,
            profile_additions_mm=additions),
        "method": "sampled_2d_polygonal_tooth_body_sweep",
        "release_flags": {
            "sampled_tooth_body_interference_screen": True,
            "backlash_adjusted_rack_profiles_used": any(v > 0 for v in additions),
            "exact_cad_boolean": False,
            "continuous_phase_proof": False,
            "3d_solid_validation": False,
            "manufacturing_release": False,
        },
    }


def screen_mesh_tolerance_matrix(*, teeth, shifts, center_distance_mm,
        module_mm=0.08, center_offsets_mm=(-0.005, 0.0, 0.005),
        shift_perturbations=(-0.02, 0.0, 0.02), phase_samples=36,
        profile_additions_mm=(0.0, 0.0)):
    """Run independent centre-distance and zero-sum shift sensitivity cases."""
    rows = []
    for delta_c in center_offsets_mm:
        dc = _finite(delta_c, "center_offset_mm")
        for delta_x in shift_perturbations:
            dx = _finite(delta_x, "shift_perturbation")
            candidate_shifts = (shifts[0]+dx, shifts[1]-dx)
            candidate_center = center_distance_mm+dc
            result = screen_mesh_swept_clearance(teeth=teeth,
                shifts=candidate_shifts, center_distance_mm=candidate_center,
                module_mm=module_mm, phase_samples=phase_samples,
                profile_additions_mm=profile_additions_mm)
            rows.append({
                "center_offset_mm": dc, "shift_perturbation": dx,
                "profile_shifts": list(candidate_shifts),
                "center_distance_mm": candidate_center,
                "result": result["sweep"],
            })
    passed = all(row["result"]["status"] == "SWEPT_CLEARANCE_SCREEN_PASS"
                 for row in rows)
    return {
        "case_count": len(rows), "cases": rows,
        "status": "TOLERANCE_MATRIX_SCREEN_PASS" if passed else "TOLERANCE_MATRIX_REJECT",
        "scope": "bounded deterministic sensitivity screen; not a production tolerance stack",
    }



def screen_mesh_phase_convergence(*, teeth, shifts, center_distance_mm,
        module_mm=0.08, resolutions=(48, 96, 192), stability_tolerance_mm=0.001,
        profile_additions_mm=(0.0, 0.0)):
    """Compare minimum sampled clearance at successively finer phase grids."""
    if not isinstance(resolutions, (tuple, list)) or len(resolutions) < 2:
        raise WP72HError("at least two phase resolutions are required")
    runs = []
    for resolution in resolutions:
        result = screen_mesh_swept_clearance(teeth=teeth, shifts=shifts,
            center_distance_mm=center_distance_mm, module_mm=module_mm,
            phase_samples=resolution, profile_additions_mm=profile_additions_mm)
        runs.append({
            "phase_samples": resolution,
            "status": result["sweep"]["status"],
            "minimum_boundary_gap_mm": result["sweep"]["minimum_boundary_gap_mm"],
        })
    deltas = [
        abs(runs[i]["minimum_boundary_gap_mm"]-
            runs[i-1]["minimum_boundary_gap_mm"])
        for i in range(1, len(runs))
    ]
    stable = all(r["status"] == "SWEPT_CLEARANCE_SCREEN_PASS" for r in runs) and (
        deltas[-1] <= _finite(stability_tolerance_mm, "stability_tolerance_mm"))
    return {
        "runs": runs, "successive_gap_deltas_mm": deltas,
        "stability_tolerance_mm": stability_tolerance_mm,
        "status": "PHASE_RESOLUTION_STABLE_SCREEN" if stable
            else "PHASE_RESOLUTION_NOT_ESTABLISHED",
        "scope": "empirical sampled-grid convergence only; not a continuous proof",
    }


def generate_c01_wp72h_validation(*, module_mm=0.08, phase_samples=96,
        tolerance_phase_samples=12):
    """Run the four C-01 mesh instances and bounded tolerance matrices."""
    meshes = [
        {"mesh_id": "MESH-10-60-A", "teeth": (10, 60),
         "shifts": (0.55, -0.55), "center_distance_mm": 2.8},
        {"mesh_id": "MESH-12-60", "teeth": (12, 60),
         "shifts": (0.45, -0.45), "center_distance_mm": 2.88},
        {"mesh_id": "MESH-10-40", "teeth": (10, 40),
         "shifts": (0.55, -0.55), "center_distance_mm": 2.0},
        {"mesh_id": "MESH-10-60-B", "teeth": (10, 60),
         "shifts": (0.55, -0.55), "center_distance_mm": 2.8},
    ]
    results = []
    for mesh in meshes:
        nominal = screen_mesh_swept_clearance(
            teeth=mesh["teeth"], shifts=mesh["shifts"],
            center_distance_mm=mesh["center_distance_mm"],
            module_mm=module_mm, phase_samples=phase_samples)
        convergence = screen_mesh_phase_convergence(
            teeth=mesh["teeth"], shifts=mesh["shifts"],
            center_distance_mm=mesh["center_distance_mm"],
            module_mm=module_mm, resolutions=(24, 48, 96))
        tolerance = screen_mesh_tolerance_matrix(
            teeth=mesh["teeth"], shifts=mesh["shifts"],
            center_distance_mm=mesh["center_distance_mm"],
            module_mm=module_mm, phase_samples=tolerance_phase_samples)
        results.append({
            **mesh, "nominal_sweep": nominal["sweep"],
            "phase_convergence": convergence,
            "tolerance_matrix": tolerance,
            "status": "PASS" if (
                nominal["sweep"]["status"] == "SWEPT_CLEARANCE_SCREEN_PASS"
                and convergence["status"] == "PHASE_RESOLUTION_STABLE_SCREEN"
                and tolerance["status"] == "TOLERANCE_MATRIX_SCREEN_PASS"
            ) else "REJECT_OR_UNRESOLVED",
        })
    passed = all(item["status"] == "PASS" for item in results)
    return {
        "candidate_id": "C01-WP72H-SWEPT-MESH-VALIDATION-001",
        "status": "PROVISIONAL_SWEPT_2D_GATE_PASS" if passed
            else "PROVISIONAL_SWEPT_2D_GATE_REJECT_OR_UNRESOLVED",
        "module_mm": module_mm, "mesh_instances": results,
        "release_flags": {
            "sampled_tooth_body_interference_screen": True,
            "all_four_meshes_screened": True,
            "phase_grid_convergence_assessed": True,
            "bounded_center_and_shift_sensitivity_assessed": True,
            "exact_cad_boolean": False,
            "continuous_phase_proof": False,
            "3d_solid_validation": False,
            "production_tolerance_stack": False,
            "manufacturing_release": False,
        },
    }
