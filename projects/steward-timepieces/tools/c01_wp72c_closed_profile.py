"""WP-72C closed periodic involute profile candidate assembly.

This module closes the WP-71 analytical involute flanks into a sampled 2-D
gear perimeter using circular tip/root arcs and radial root connectors.
It is a computational profile candidate, NOT a rack-generated trochoidal
root, a 3-D solid, or a validated interference/manufacturing result.
"""
from __future__ import annotations
from math import acos, atan2, cos, hypot, isfinite, pi, sin, sqrt, tan


class WP72CProfileError(ValueError):
    pass


def _finite(v, name):
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not isfinite(v):
        raise WP72CProfileError(f"{name} must be finite")
    return float(v)


def closed_involute_gear_profile(*, module_mm: float, teeth: int,
        pressure_angle_deg: float = 20.0, addendum_coefficient: float = 1.0,
        dedendum_coefficient: float = 1.25, profile_shift: float = 0.0,
        flank_samples: int = 32, tip_arc_samples: int = 8,
        root_arc_samples: int = 12, evidence_id: str = "WP72C-PROVISIONAL",
        source_revision: str = "WP72C-A") -> dict:
    """Assemble one closed, periodic gear outline from two involute flanks/tooth.

    Root closure uses radial connectors from base circle to root circle and
    circular root lands. This deliberately does not pretend to model the
    rack-generated trochoidal root or undercut. Tooth tip and root arcs are
    sampled in polar coordinates. All coordinates are gear-fixed XY mm.
    """
    m = _finite(module_mm, "module_mm")
    alpha_deg = _finite(pressure_angle_deg, "pressure_angle_deg")
    ha = _finite(addendum_coefficient, "addendum_coefficient")
    hf = _finite(dedendum_coefficient, "dedendum_coefficient")
    x = _finite(profile_shift, "profile_shift")
    if m <= 0 or not 0 < alpha_deg < 45 or ha <= 0 or hf <= 0:
        raise WP72CProfileError("invalid gear dimensions")
    if isinstance(teeth, bool) or not isinstance(teeth, int) or teeth < 6:
        raise WP72CProfileError("teeth must be integer >= 6")
    for value, name, lo, hi in ((flank_samples,"flank_samples",4,500),
                                (tip_arc_samples,"tip_arc_samples",2,100),
                                (root_arc_samples,"root_arc_samples",2,500)):
        if isinstance(value,bool) or not isinstance(value,int) or not lo <= value <= hi:
            raise WP72CProfileError(f"{name} must be {lo}..{hi}")
    if not evidence_id or not source_revision:
        raise WP72CProfileError("evidence_id and source_revision are required")

    alpha = alpha_deg*pi/180
    rp = m*teeth/2
    rb = rp*cos(alpha)
    ra = rp + m*(ha+x)
    rf = rp - m*(hf-x)
    if ra <= rb or rf <= 0:
        raise WP72CProfileError("invalid base/addendum/root radius relationship")
    tmax = sqrt((ra/rb)**2-1)
    inv = lambda a: tan(a)-a
    half_pitch = pi/(2*teeth) + 2*x*tan(alpha)/teeth
    half_base = half_pitch + inv(alpha)
    half_tip = half_base - inv(acos(rb/ra))
    tip_thickness = 2*ra*half_tip
    if half_tip <= 0 or tip_thickness <= 0:
        raise WP72CProfileError("non-positive addendum tooth thickness")
    if 2*half_base >= 2*pi/teeth:
        raise WP72CProfileError("base tooth thickness consumes the tooth pitch")

    points=[]
    def append_p(radius, angle):
        p=[radius*cos(angle), radius*sin(angle)]
        if not points or hypot(p[0]-points[-1][0],p[1]-points[-1][1]) > 1e-12:
            points.append(p)

    pitch=2*pi/teeth
    for tooth in range(teeth):
        center=tooth*pitch
        left_root=center-half_base
        right_root=center+half_base
        # Left radial root connector and involute flank, base to tip.
        append_p(rf,left_root)
        append_p(rb,left_root)
        for j in range(1,flank_samples+1):
            t=tmax*j/flank_samples
            append_p(rb*sqrt(1+t*t), left_root + (t-atan2(t,1.0)))
        # Circular addendum land, left flank tip to right flank tip.
        for j in range(1,tip_arc_samples+1):
            a=-half_tip + 2*half_tip*j/tip_arc_samples
            append_p(ra,center+a)
        # Right flank tip to base.
        for j in range(flank_samples-1,-1,-1):
            t=tmax*j/flank_samples
            append_p(rb*sqrt(1+t*t), center+half_base-(t-atan2(t,1.0)))
        append_p(rf,right_root)
        # Circular root land to the next tooth's left root point.
        next_left=(tooth+1)*pitch-half_base
        for j in range(1,root_arc_samples+1):
            a=right_root+(next_left-right_root)*j/root_arc_samples
            append_p(rf,a)

    if len(points)>1 and hypot(points[-1][0]-points[0][0],points[-1][1]-points[0][1]) <= 1e-10:
        points.pop()
    if len(points)<3:
        raise WP72CProfileError("profile assembly produced fewer than three vertices")
    area2=sum(points[i][0]*points[(i+1)%len(points)][1]-
              points[(i+1)%len(points)][0]*points[i][1] for i in range(len(points)))
    if area2 <= 1e-12:
        raise WP72CProfileError("profile is degenerate or has unexpected winding")
    radial=[hypot(p[0],p[1]) for p in points]
    return {
        "profile_id":f"C01-WP72C-Z{teeth}-X{x:+.3f}",
        "teeth":teeth,"module_mm":m,"pressure_angle_deg":alpha_deg,
        "profile_shift":x,"pitch_radius_mm":rp,"base_radius_mm":rb,
        "addendum_radius_mm":ra,"root_radius_mm":rf,
        "tip_thickness_mm":tip_thickness,
        "flank_samples_per_side":flank_samples,
        "tip_arc_samples_per_tooth":tip_arc_samples,
        "root_arc_samples_per_tooth":root_arc_samples,
        "vertex_count":len(points),"signed_area_mm2":area2/2,
        "radial_min_mm":min(radial),"radial_max_mm":max(radial),
        "closed_xy_mm":points,
        "closure":"implicit_last_to_first_segment",
        "root_model":"RADIAL_CONNECTOR_PLUS_CIRCULAR_ROOT_LAND_NOT_GENERATED_TROCHOID",
        "status":"CLOSED_SAMPLED_INVOLUTE_PROFILE_CANDIDATE",
        "evidence_id":evidence_id,"source_revision":source_revision,
        "limitations":[
            "not derived from WP-72B rack rolling-envelope traces",
            "root connectors and root lands are not rack-generated trochoids",
            "no swept cutter or tooth-body Boolean collision validation",
            "no strength, lubrication, elastic, thermal, or manufacturing qualification"
        ]
    }


def generate_mesh_profile_candidates(*, module_mm: float, pressure_angle_deg: float,
        mesh_instances: list[dict], profile_shift_allocations: dict | None = None,
        **sampling) -> dict:
    """Generate both closed member outlines for each declared physical mesh."""
    if not isinstance(mesh_instances,list) or not mesh_instances:
        raise WP72CProfileError("mesh_instances must be a non-empty list")
    allocations=profile_shift_allocations or {}
    result=[]
    for mesh in mesh_instances:
        if not isinstance(mesh,dict) or not isinstance(mesh.get("teeth"),list) or len(mesh["teeth"])!=2:
            raise WP72CProfileError("each mesh requires exactly two tooth counts")
        shifts=allocations.get(mesh["mesh_id"],[0.0,0.0])
        if not isinstance(shifts,(list,tuple)) or len(shifts)!=2:
            raise WP72CProfileError("each profile shift allocation must contain two values")
        members=[]
        for i,z in enumerate(mesh["teeth"]):
            members.append(closed_involute_gear_profile(module_mm=module_mm,teeth=z,
                pressure_angle_deg=pressure_angle_deg,profile_shift=shifts[i],
                evidence_id=f"WP72C-{mesh['mesh_id']}",**sampling))
        result.append({"mesh_id":mesh["mesh_id"],"teeth":mesh["teeth"],
                       "center_distance_mm":mesh.get("center_distance_mm"),
                       "members":members,"status":"CLOSED_PROFILE_CANDIDATES_ONLY"})
    return {
        "candidate_id":"C01-WP72C-CLOSED-PROFILE-SET-001",
        "status":"PROVISIONAL_NOT_SELECTED",
        "mesh_instances":result,
        "release_flags":{"closed_2d_profiles":True,"rack_generated_roots":False,
                         "phase_resolved_tooth_collision":False,
                         "profile_shift_optimized":False,"manufacturing_release":False}
    }
