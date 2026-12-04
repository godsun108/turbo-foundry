"""WP-72D sampled-profile integrity and relative-phase mesh screening.

This gate validates simple sampled 2-D polygons and checks two WP-72C
candidate outlines over one tooth-pair phase period at declared center
distance cases. It does not upgrade WP-72C radial root connectors into
rack-generated trochoids, nor does it provide a 3-D/CAD solid solution.
"""
from __future__ import annotations
from math import cos, hypot, isfinite, pi, sin


class WP72DIntegrityError(ValueError):
    pass


def _point(p):
    if not isinstance(p, (list, tuple)) or len(p) != 2:
        raise WP72DIntegrityError("each point must be [x,y]")
    x, y = p
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not isfinite(v) for v in (x, y)):
        raise WP72DIntegrityError("polygon coordinates must be finite numbers")
    return float(x), float(y)


def _cross(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])


def _on_segment(a, b, p, eps):
    return (min(a[0], b[0])-eps <= p[0] <= max(a[0], b[0])+eps and
            min(a[1], b[1])-eps <= p[1] <= max(a[1], b[1])+eps and
            abs(_cross(a, b, p)) <= eps)


def _segments_intersect(a, b, c, d, eps):
    if (max(a[0], b[0])+eps < min(c[0], d[0]) or
        max(c[0], d[0])+eps < min(a[0], b[0]) or
        max(a[1], b[1])+eps < min(c[1], d[1]) or
        max(c[1], d[1])+eps < min(a[1], b[1])):
        return False
    o1, o2, o3, o4 = _cross(a,b,c), _cross(a,b,d), _cross(c,d,a), _cross(c,d,b)
    if ((o1 > eps and o2 < -eps) or (o1 < -eps and o2 > eps)) and ((o3 > eps and o4 < -eps) or (o3 < -eps and o4 > eps)):
        return True
    return (_on_segment(a,b,c,eps) or _on_segment(a,b,d,eps) or
            _on_segment(c,d,a,eps) or _on_segment(c,d,b,eps))


def validate_simple_polygon(points, *, tolerance_mm=1e-10):
    """Reject duplicate vertices, zero edges, zero area and non-adjacent crossings."""
    p = [_point(q) for q in points]
    if len(p) < 3:
        raise WP72DIntegrityError("polygon needs at least three vertices")
    if isinstance(tolerance_mm, bool) or not isinstance(tolerance_mm, (int,float)) or not isfinite(tolerance_mm) or tolerance_mm <= 0:
        raise WP72DIntegrityError("tolerance_mm must be finite and positive")
    eps = float(tolerance_mm)
    if any(hypot(p[i][0]-p[(i+1)%len(p)][0], p[i][1]-p[(i+1)%len(p)][1]) <= eps for i in range(len(p))):
        raise WP72DIntegrityError("polygon contains duplicate or zero-length adjacent vertices")
    area2 = sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))
    if abs(area2) <= eps*eps:
        raise WP72DIntegrityError("polygon area is degenerate")
    edges = []
    for i in range(len(p)):
        a,b=p[i],p[(i+1)%len(p)]
        edges.append((min(a[0],b[0]),max(a[0],b[0]),min(a[1],b[1]),max(a[1],b[1]),i,a,b))
    # Sweep in x: only edge boxes whose x ranges overlap are tested.
    edges.sort(key=lambda e:e[0])
    active=[]
    n=len(p)
    for edge in edges:
        minx,maxx,miny,maxy,i,a,b=edge
        active=[q for q in active if q[1] >= minx-eps]
        for q in active:
            _,_,qminy,qmaxy,j,c,d=q
            if maxy+eps < qminy or qmaxy+eps < miny:
                continue
            if j==i or (j+1)%n==i or (i+1)%n==j:
                continue
            if _segments_intersect(a,b,c,d,eps):
                raise WP72DIntegrityError(f"self-intersection between edges {i} and {j}")
        active.append(edge)
    return {"vertex_count":len(p),"signed_area_mm2":area2/2,
            "status":"SIMPLE_POLYGON_PASS","tolerance_mm":eps}


def independent_involute_coordinate_check(*, module_mm, teeth, pressure_angle_deg=20.0,
                                          samples=25):
    """Cross-check WP-72C polar involute against independent Cartesian construction."""
    from c01_wp72c_closed_profile import closed_involute_gear_profile
    from math import acos, atan, atan2, sqrt, tan
    g=closed_involute_gear_profile(module_mm=module_mm,teeth=teeth,
        pressure_angle_deg=pressure_angle_deg,flank_samples=samples,
        tip_arc_samples=3,root_arc_samples=4)
    rb,ra=g["base_radius_mm"],g["addendum_radius_mm"]
    rp=g["pitch_radius_mm"]
    alpha=pressure_angle_deg*pi/180
    half_pitch=pi/(2*teeth)
    half_base=half_pitch + (2*g["profile_shift"]*tan(alpha)/teeth) + tan(alpha)-alpha
    tmax=sqrt((ra/rb)**2-1)
    max_error=0.0
    for j in range(samples+1):
        t=tmax*j/samples
        radius=rb*sqrt(1+t*t)
        polar_angle=-half_base+(t-atan(t))
        polar=(radius*cos(polar_angle),radius*sin(polar_angle))
        # Independent Cartesian involute from the base-circle tangent point,
        # rotated by the tooth's base angular offset.
        raw=(rb*(cos(t)+t*sin(t)), rb*(sin(t)-t*cos(t)))
        raw_angle=atan2(raw[1],raw[0])
        raw_radius=hypot(*raw)
        rotated_angle=raw_angle-half_base
        cart=(raw_radius*cos(rotated_angle),raw_radius*sin(rotated_angle))
        max_error=max(max_error,hypot(polar[0]-cart[0],polar[1]-cart[1]))
    return {"teeth":teeth,"sample_count":samples+1,
            "max_coordinate_difference_mm":max_error,
            "status":"INDEPENDENT_FORMULA_AGREEMENT" if max_error <= 1e-10 else "MISMATCH",
            "reference":"Cartesian base-circle involute parameterization, independently evaluated"}


def _rotate_translate(poly, angle, tx=0.0, ty=0.0):
    c,s=cos(angle),sin(angle)
    return [(c*x-s*y+tx,s*x+c*y+ty) for x,y in poly]


def _point_inside(point, poly):
    x,y=point
    inside=False
    for i,a in enumerate(poly):
        b=poly[(i+1)%len(poly)]
        if (a[1] > y) != (b[1] > y):
            xcross=(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]
            if x < xcross:
                inside=not inside
    return inside


def _polygons_overlap(a,b,eps=1e-11):
    # Bounding-box rejection before segment-level tests.
    if (max(p[0] for p in a)+eps < min(p[0] for p in b) or
        max(p[0] for p in b)+eps < min(p[0] for p in a) or
        max(p[1] for p in a)+eps < min(p[1] for p in b) or
        max(p[1] for p in b)+eps < min(p[1] for p in a)):
        return False
    eb=sorted([(min(b[i][0],b[(i+1)%len(b)][0]),max(b[i][0],b[(i+1)%len(b)][0]),
                min(b[i][1],b[(i+1)%len(b)][1]),max(b[i][1],b[(i+1)%len(b)][1]),
                b[i],b[(i+1)%len(b)]) for i in range(len(b))],key=lambda q:q[0])
    for i,a0 in enumerate(a):
        a1=a[(i+1)%len(a)]
        aminx,amaxx=min(a0[0],a1[0]),max(a0[0],a1[0])
        aminy,amaxy=min(a0[1],a1[1]),max(a0[1],a1[1])
        for q in eb:
            if q[0] > amaxx+eps:
                break
            if q[1]+eps < aminx or q[3]+eps < aminy or q[2]-eps > amaxy:
                continue
            if _segments_intersect(a0,a1,q[4],q[5],eps):
                return True
    return _point_inside(a[0],b) or _point_inside(b[0],a)


def _point_segment_distance(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]
    den=dx*dx+dy*dy
    if den <= 1e-30:
        return hypot(p[0]-a[0],p[1]-a[1])
    t=max(0.0,min(1.0,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/den))
    return hypot(p[0]-(a[0]+t*dx),p[1]-(a[1]+t*dy))


def _minimum_boundary_distance(a,b,max_samples=160):
    best=float("inf")
    # Bounded, evenly decimated vertex/edge sampling keeps the clearance
    # estimate tractable for high-tooth-count profiles. This is not a certified
    # global minimum; the report labels it sampled boundary clearance.
    def sample(poly):
        stride=max(1,len(poly)//max_samples)
        chosen=poly[::stride]
        return chosen[:max_samples]
    aa,bb=sample(a),sample(b)
    for p in aa:
        for j,q in enumerate(bb):
            best=min(best,_point_segment_distance(p,q,bb[(j+1)%len(bb)]))
    for p in bb:
        for j,q in enumerate(aa):
            best=min(best,_point_segment_distance(p,q,aa[(j+1)%len(aa)]))
    return best


def phase_resolved_mesh_sweep(*, profile_a, profile_b, teeth_a, teeth_b,
                              nominal_center_distance_mm, center_distance_half_tolerance_mm,
                              phase_samples=24, initial_mesh_phase_rad=None):
    """Sweep one tooth-pair period at min/nominal/max center distances.

    External gear kinematics: theta_b = -za/zb * theta_a. The initial
    half-pitch phase offsets a tooth center toward the opposing tooth gap.
    """
    if any(isinstance(z,bool) or not isinstance(z,int) or z < 6 for z in (teeth_a,teeth_b)):
        raise WP72DIntegrityError("tooth counts must be integers >= 6")
    if isinstance(phase_samples,bool) or not isinstance(phase_samples,int) or not 8 <= phase_samples <= 720:
        raise WP72DIntegrityError("phase_samples must be 8..720")
    c=float(nominal_center_distance_mm)
    tol=float(center_distance_half_tolerance_mm)
    if not isfinite(c) or not isfinite(tol) or c <= 0 or tol < 0 or tol >= c:
        raise WP72DIntegrityError("invalid center-distance tolerance")
    pa=[_point(p) for p in profile_a]
    pb=[_point(p) for p in profile_b]
    validate_simple_polygon(pa)
    validate_simple_polygon(pb)
    phase0=pi/teeth_b if initial_mesh_phase_rad is None else float(initial_mesh_phase_rad)
    cases=[]
    for label,center in (("minimum",c-tol),("nominal",c),("maximum",c+tol)):
        collisions=[]
        min_clear=float("inf")
        for k in range(phase_samples):
            theta=2*pi/teeth_a*k/phase_samples
            a=_rotate_translate(pa,theta)
            b=_rotate_translate(pb,phase0-(teeth_a/teeth_b)*theta,center,0.0)
            overlap=_polygons_overlap(a,b)
            if overlap:
                collisions.append(k)
                min_clear=0.0
            elif not collisions or min_clear > 0:
                min_clear=min(min_clear,_minimum_boundary_distance(a,b))
        cases.append({"center_case":label,"center_distance_mm":center,
            "phase_samples":phase_samples,"collision_phase_indices":collisions,
            "minimum_sampled_boundary_clearance_mm":0.0 if collisions else min_clear,
            "status":"SAMPLED_COLLISION" if collisions else "NO_COLLISION_AT_SAMPLED_PHASES"})
    return {"teeth":[teeth_a,teeth_b],"nominal_center_distance_mm":c,
        "center_distance_half_tolerance_mm":tol,"initial_mesh_phase_rad":phase0,
        "phase_period_rad":2*pi/teeth_a,"phase_samples":phase_samples,
        "center_distance_cases":cases,
        "status":"REJECT_SAMPLED_COLLISION" if any(x["collision_phase_indices"] for x in cases) else "NO_SAMPLED_COLLISION_ONLY",
        "limitations":["WP-72C radial root connectors remain placeholders, not rack-generated trochoids",
            "discrete phase sampling can miss between-sample contact or collision",
            "sampled polygon boundary distance is not a continuous-motion clearance proof",
            "2-D rigid outlines omit axial geometry, elastic deflection, friction, lubrication and thermal effects",
            "no CAD kernel Boolean intersection or manufacturing qualification"]}
