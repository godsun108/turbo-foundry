"""WP-72E active rack-cutter envelope traces for C-01 gear-root candidates.

The generated curves are rack-envelope traces from the declared active cutter
boundary (flanks, rounded tip corners, and tip land). They are not yet a
closed gear perimeter or a validated swept-solid Boolean result.
"""
from __future__ import annotations
from math import cos, hypot, isfinite, sin


class WP72ERackRootError(ValueError):
    pass


def _finite(v, name):
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not isfinite(v):
        raise WP72ERackRootError(f"{name} must be finite")
    return float(v)


def _map_envelope_point(x, y, tx, ty, radius):
    if abs(tx) <= 1e-9:
        raise WP72ERackRootError("active cutter boundary has a near-vertical tangent singularity")
    theta=(x+y*ty/tx)/radius
    vx=x-radius*theta
    vy=y+radius
    ct,st=cos(theta),sin(theta)
    return (ct*vx+st*vy, -st*vx+ct*vy, theta)


def _cross(a,b):
    return a[0]*b[1]-a[1]*b[0]


def active_cutter_chain(outline_xy_mm, *, tolerance_mm=1e-10):
    """Extract the open active cutter boundary, excluding the bottom backing edge.

    WP-72A's rounded trapezoid is a closed convex polygon. The lowest
    horizontal edge is the non-cutting backing/base edge; the remaining
    connected perimeter is the two flanks, rounded tip corners, and tip land.
    """
    p=[(_finite(q[0],"cutter_x"),_finite(q[1],"cutter_y")) for q in outline_xy_mm]
    if len(p)>1 and hypot(p[0][0]-p[-1][0],p[0][1]-p[-1][1])<=tolerance_mm:
        p.pop()
    if len(p)<4:
        raise WP72ERackRootError("cutter outline requires at least four vertices")
    candidates=[]
    for i,a in enumerate(p):
        b=p[(i+1)%len(p)]
        dx,dy=b[0]-a[0],b[1]-a[1]
        # WP-72A's sampled corner fillets omit exact arc endpoints, so the
        # nominally straight top/base lands can be represented by a very
        # slightly sloped chord. Select the lowest near-horizontal chord.
        if abs(dx)>tolerance_mm and abs(dy)<=0.20*abs(dx):
            candidates.append(((a[1]+b[1])/2,i))
    if not candidates:
        raise WP72ERackRootError("cannot identify the near-horizontal backing edge")
    lowest=min(item[0] for item in candidates)
    vertical_span=max(q[1] for q in p)-min(q[1] for q in p)
    near_bottom=[item for item in candidates if item[0] <= lowest+0.05*vertical_span]
    # The backing land is the long near-horizontal segment at the lowest
    # ordinate; tiny adjacent fillet chords are not mistaken for the base.
    _,base_edge=max(near_bottom,key=lambda item:
        hypot(p[(item[1]+1)%len(p)][0]-p[item[1]][0],
              p[(item[1]+1)%len(p)][1]-p[item[1]][1]))
    # Traverse the perimeter from the end of the backing edge to its start.
    chain=[p[(base_edge+1)%len(p)]]
    index=(base_edge+2)%len(p)
    while index!=(base_edge+1)%len(p):
        chain.append(p[index])
        index=(index+1)%len(p)
        if len(chain)>len(p):
            raise WP72ERackRootError("active cutter boundary traversal failed")
    if len(chain)<3:
        raise WP72ERackRootError("active cutter boundary is degenerate")
    return {"active_boundary_xy_mm":[list(q) for q in chain],
            "excluded_backing_edge_index":base_edge,
            "active_segment_count":len(chain)-1,
            "status":"ACTIVE_CUTTER_BOUNDARY_EXTRACTED"}


def rack_generated_root_trace(*, cutter_outline_xy_mm, pitch_radius_mm,
                              samples_per_segment=16, derivative_check_samples=7):
    """Generate the active cutter envelope in gear-fixed coordinates.

    For rack point p=(x,y), unit tangent t=(tx,ty), pitch radius r, and
    rack translation -r*theta, the envelope condition is
        tx*(-x + r*theta) - ty*y = 0.
    The resulting point is R(-theta) * [x-r*theta, y+r].
    """
    r=_finite(pitch_radius_mm,"pitch_radius_mm")
    if r<=0:
        raise WP72ERackRootError("pitch_radius_mm must be positive")
    if isinstance(samples_per_segment,bool) or not isinstance(samples_per_segment,int) or not 4<=samples_per_segment<=1000:
        raise WP72ERackRootError("samples_per_segment must be 4..1000")
    if isinstance(derivative_check_samples,bool) or not isinstance(derivative_check_samples,int) or not 3<=derivative_check_samples<=100:
        raise WP72ERackRootError("derivative_check_samples must be 3..100")
    active=active_cutter_chain(cutter_outline_xy_mm)
    chain=[tuple(q) for q in active["active_boundary_xy_mm"]]
    trace=[]
    segments=[]
    max_condition_residual=0.0
    max_tangent_alignment_error=0.0
    for i,(a,b) in enumerate(zip(chain,chain[1:])):
        dx,dy=b[0]-a[0],b[1]-a[1]
        length=hypot(dx,dy)
        if length<=1e-12:
            raise WP72ERackRootError("active cutter contains a zero-length segment")
        tx,ty=dx/length,dy/length
        if abs(tx)<=1e-9:
            raise WP72ERackRootError(f"active cutter segment {i} is singular")
        start=len(trace)
        for j in range(samples_per_segment+1):
            u=j/samples_per_segment
            x=a[0]+u*dx
            y=a[1]+u*dy
            gx,gy,theta=_map_envelope_point(x,y,tx,ty,r)
            residual=abs(tx*(-x+r*theta)-ty*y)
            max_condition_residual=max(max_condition_residual,residual)
            trace.append([gx,gy])
        # Independent finite-difference check: the generated envelope tangent
        # must align with the transformed cutter tangent at interior samples.
        h=min(1e-4,0.2/samples_per_segment)
        for j in range(derivative_check_samples):
            u=0.2+0.6*j/max(1,derivative_check_samples-1)
            def mapped(v):
                x=a[0]+v*dx
                y=a[1]+v*dy
                qx,qy,_=_map_envelope_point(x,y,tx,ty,r)
                return qx,qy
            qm=mapped(u-h)
            qp=mapped(u+h)
            deriv=(qp[0]-qm[0],qp[1]-qm[1])
            x=a[0]+u*dx
            y=a[1]+u*dy
            _,_,theta=_map_envelope_point(x,y,tx,ty,r)
            ct,st=cos(theta),sin(theta)
            cutter_tangent=(ct*tx+st*ty,-st*tx+ct*ty)
            denom=hypot(*deriv)*hypot(*cutter_tangent)
            if denom>1e-18:
                alignment=abs(_cross(deriv,cutter_tangent))/denom
                max_tangent_alignment_error=max(max_tangent_alignment_error,alignment)
        segments.append({"segment_index":i,"start":start,
            "end":len(trace)-1,"cutter_segment_length_mm":length,
            "cutter_tangent_xy":[tx,ty]})
    return {"pitch_radius_mm":r,
        "active_cutter_boundary_xy_mm":[list(q) for q in chain],
        "excluded_backing_edge_index":active["excluded_backing_edge_index"],
        "root_envelope_trace_xy_mm":trace,
        "trace_point_count":len(trace),
        "samples_per_segment":samples_per_segment,
        "segment_ranges":segments,
        "max_envelope_condition_residual_mm2":max_condition_residual,
        "max_finite_difference_tangent_alignment_error":max_tangent_alignment_error,
        "kinematics":"R(-theta) * [x-r*theta, y+r]",
        "envelope_condition":"tx*(-x+r*theta)-ty*y=0",
        "status":"RACK_GENERATED_ROOT_ENVELOPE_TRACE_ONLY",
        "limitations":[
            "open sampled envelope trace, not a closed tooth perimeter",
            "active cutter boundary is a provisional WP-72A rounded trapezoid",
            "no cutter/blank Boolean subtraction or complementary material-side proof",
            "no validated join to involute flank or neighboring root land",
            "no full-cycle solid collision, strength, lubrication, or manufacturing qualification"
        ]}


def generate_c01_root_trace_candidates(*, module_mm, pressure_angle_deg,
        addendum_coefficient, dedendum_coefficient, cutter_tip_radius_coefficient,
        mesh_instances, samples_per_segment=16):
    """Generate provisional active rack-envelope traces for all C-01 gear members."""
    from c01_wp72a_geometry import rack_cutter_with_fillet
    m=_finite(module_mm,"module_mm")
    if m<=0 or not isinstance(mesh_instances,list) or not mesh_instances:
        raise WP72ERackRootError("positive module and non-empty mesh instance list required")
    cutter=rack_cutter_with_fillet(module_mm=m,
        pressure_angle_deg=pressure_angle_deg,
        addendum_coefficient=addendum_coefficient,
        dedendum_coefficient=dedendum_coefficient,
        tip_radius_coefficient=cutter_tip_radius_coefficient,
        samples_per_corner=32)
    results=[]
    for mesh in mesh_instances:
        if not isinstance(mesh,dict) or not isinstance(mesh.get("teeth"),list) or len(mesh["teeth"])!=2:
            raise WP72ERackRootError("each mesh instance requires exactly two tooth counts")
        members=[]
        for index,z in enumerate(mesh["teeth"]):
            if isinstance(z,bool) or not isinstance(z,int) or z<6:
                raise WP72ERackRootError("tooth counts must be integers >= 6")
            radius=m*z/2
            generated=rack_generated_root_trace(
                cutter_outline_xy_mm=cutter["filleted_outline_xy_mm"],
                pitch_radius_mm=radius,
                samples_per_segment=samples_per_segment)
            members.append({"member_index":index,"teeth":z,
                "pitch_radius_mm":radius,"root_trace":generated})
        results.append({"mesh_id":mesh["mesh_id"],"teeth":mesh["teeth"],
            "center_distance_mm":mesh["center_distance_mm"],
            "members":members,"status":"ROOT_TRACE_CANDIDATES_ONLY"})
    return {"candidate_id":"C01-WP72E-RACK-ROOT-TRACE-001",
        "status":"PROVISIONAL_NOT_SELECTED",
        "module_mm":m,"pressure_angle_deg":pressure_angle_deg,
        "cutter_tip_radius_coefficient":cutter_tip_radius_coefficient,
        "cutter_outline_xy_mm":cutter["filleted_outline_xy_mm"],
        "mesh_instances":results,
        "release_flags":{"rack_root_traces_generated":True,
            "closed_gear_tooth_profiles":False,"cutter_boolean_validation":False,
            "continuous_mesh_clearance":False,"profile_shift_optimized":False,
            "manufacturing_release":False}}
