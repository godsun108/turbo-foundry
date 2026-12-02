"""WP-72I exact-predicate verification for sampled polygon geometry.

Coordinates are the binary floating-point values supplied to this module,
converted exactly to rational numbers before geometric predicates. This gives
exact predicates for the represented polygon vertices; it does NOT turn sampled
polygons into exact involute curves or prove continuous-time/3-D clearance.
"""
from __future__ import annotations

from bisect import bisect_right
from fractions import Fraction
from math import isfinite


class WP72IError(ValueError):
    pass


def _q(value, field):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise WP72IError(f"{field} must be a finite number")
    if not isfinite(value):
        raise WP72IError(f"{field} must be a finite number")
    return Fraction(value) if isinstance(value, int) else Fraction.from_float(value)


def _polygon(points, field):
    if not isinstance(points, (list, tuple)) or len(points) < 3:
        raise WP72IError(f"{field} requires at least three vertices")
    result = []
    for i, point in enumerate(points):
        if not isinstance(point, (list, tuple)) or len(point) != 2:
            raise WP72IError(f"{field}[{i}] must be an XY pair")
        result.append((_q(point[0], field), _q(point[1], field)))
    area2 = sum(
        result[i][0] * result[(i + 1) % len(result)][1]
        - result[(i + 1) % len(result)][0] * result[i][1]
        for i in range(len(result))
    )
    if area2 == 0:
        raise WP72IError(f"{field} must enclose non-zero area")
    return result


def _orient(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _on_segment(a, b, p):
    return (
        _orient(a, b, p) == 0
        and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
        and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
    )


def _boxes_overlap(a, b):
    return not (
        a[2] < b[0] or b[2] < a[0]
        or a[3] < b[1] or b[3] < a[1]
    )


def _edge_box(a, b):
    return (min(a[0], b[0]), min(a[1], b[1]),
            max(a[0], b[0]), max(a[1], b[1]))


def _segments_intersect(a, b, c, d):
    if not _boxes_overlap(_edge_box(a, b), _edge_box(c, d)):
        return False
    o1, o2 = _orient(a, b, c), _orient(a, b, d)
    o3, o4 = _orient(c, d, a), _orient(c, d, b)
    if ((o1 > 0 and o2 < 0) or (o1 < 0 and o2 > 0)) and (
        (o3 > 0 and o4 < 0) or (o3 < 0 and o4 > 0)
    ):
        return True
    return (
        (o1 == 0 and _on_segment(a, b, c))
        or (o2 == 0 and _on_segment(a, b, d))
        or (o3 == 0 and _on_segment(c, d, a))
        or (o4 == 0 and _on_segment(c, d, b))
    )


def _inside(point, polygon):
    x, y = point
    inside = False
    for i, a in enumerate(polygon):
        b = polygon[(i + 1) % len(polygon)]
        if _on_segment(a, b, point):
            return True
        if (a[1] > y) != (b[1] > y):
            x_hit = a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
            if x < x_hit:
                inside = not inside
    return inside


def polygon_relation_exact(points_a, points_b):
    """Classify two simple polygon boundaries with exact rational predicates.

    Boundary touch counts as contact/intersection. Inputs may be float-based
    sampled CAD polygons; each float is interpreted as its exact binary value.
    """
    a = _polygon(points_a, "polygon_a")
    b = _polygon(points_b, "polygon_b")
    box_a = (min(p[0] for p in a), min(p[1] for p in a),
             max(p[0] for p in a), max(p[1] for p in a))
    box_b = (min(p[0] for p in b), min(p[1] for p in b),
             max(p[0] for p in b), max(p[1] for p in b))
    if not _boxes_overlap(box_a, box_b):
        return {"intersects": False, "relation": "DISJOINT",
                "predicate": "EXACT_RATIONAL_POLYGON_PREDICATES"}

    edges_b = []
    max_edge_dx = Fraction(0)
    for j, p in enumerate(b):
        q = b[(j + 1) % len(b)]
        box = _edge_box(p, q)
        max_edge_dx = max(max_edge_dx, box[2] - box[0])
        edges_b.append((box[0], box, p, q))
    edges_b.sort(key=lambda item: item[0])
    min_xs = [item[0] for item in edges_b]

    for i, p in enumerate(a):
        q = a[(i + 1) % len(a)]
        box_a_edge = _edge_box(p, q)
        first = bisect_right(min_xs, box_a_edge[0] - max_edge_dx - Fraction(1))
        stop = bisect_right(min_xs, box_a_edge[2])
        for _, box_b_edge, r, s in edges_b[first:stop]:
            if box_b_edge[2] < box_a_edge[0]:
                continue
            if not _boxes_overlap(box_a_edge, box_b_edge):
                continue
            if _segments_intersect(p, q, r, s):
                return {"intersects": True, "relation": "BOUNDARY_CONTACT_OR_CROSSING",
                        "predicate": "EXACT_RATIONAL_POLYGON_PREDICATES"}

    if _inside(a[0], b):
        relation = "A_CONTAINED_IN_B"
        intersects = True
    elif _inside(b[0], a):
        relation = "B_CONTAINED_IN_A"
        intersects = True
    else:
        relation = "DISJOINT"
        intersects = False
    return {"intersects": intersects, "relation": relation,
            "predicate": "EXACT_RATIONAL_POLYGON_PREDICATES"}
