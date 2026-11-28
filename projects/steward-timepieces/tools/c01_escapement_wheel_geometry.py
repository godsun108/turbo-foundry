"""Evidence-gated parametric patterning for a supplied C-01 escape-wheel tooth sector.

This tool does NOT invent a Swiss-lever tooth form. It accepts one complete,
dimensioned 2D sector profile from controlled evidence, validates its sector
envelope, patterns it around the wheel axis, and emits OpenSCAD source.
The result is a candidate solid, not a validated escapement or manufacturing part.
"""
from __future__ import annotations
from math import atan2, degrees, hypot, isfinite
from typing import Any


def _finite(value: Any, name: str) -> float:
    if isinstance(value, bool):
        raise ValueError(f"{name} must be finite numeric")
    try:
        result = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must be finite numeric") from exc
    if not isfinite(result):
        raise ValueError(f"{name} must be finite numeric")
    return result


def _positive_int(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError(f"{name} must be a positive integer")
    return value


def _simple_polygon(points: list[tuple[float, float]]) -> None:
    def orient(a, b, c):
        return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    def on_segment(a, b, p):
        return (min(a[0],b[0])-1e-10 <= p[0] <= max(a[0],b[0])+1e-10
                and min(a[1],b[1])-1e-10 <= p[1] <= max(a[1],b[1])+1e-10)
    def intersects(a,b,c,d):
        o1,o2,o3,o4=orient(a,b,c),orient(a,b,d),orient(c,d,a),orient(c,d,b)
        if ((o1 > 1e-10 and o2 < -1e-10) or (o1 < -1e-10 and o2 > 1e-10)) and ((o3 > 1e-10 and o4 < -1e-10) or (o3 < -1e-10 and o4 > 1e-10)):
            return True
        return ((abs(o1)<=1e-10 and on_segment(a,b,c)) or
                (abs(o2)<=1e-10 and on_segment(a,b,d)) or
                (abs(o3)<=1e-10 and on_segment(c,d,a)) or
                (abs(o4)<=1e-10 and on_segment(c,d,b)))
    n=len(points)
    for i in range(n):
        a,b=points[i],points[(i+1)%n]
        for j in range(i+1,n):
            if j==i or j==(i+1)%n or (j+1)%n==i:
                continue
            c,d=points[j],points[(j+1)%n]
            if intersects(a,b,c,d):
                raise ValueError("sector_profile_xy_mm must be a simple non-self-intersecting polygon")


def validate_wheel_input(data: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise ValueError("input must be an object")
    for key in ("component_id", "configuration_revision", "source_revision", "evidence_id", "profile_definition"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f"{key} is required")
    teeth=_positive_int(data.get("tooth_count"),"tooth_count")
    thickness=_finite(data.get("thickness_mm"),"thickness_mm")
    bore=_finite(data.get("bore_diameter_mm"),"bore_diameter_mm")
    if thickness<=0 or bore<=0:
        raise ValueError("thickness_mm and bore_diameter_mm must be positive")
    raw=data.get("sector_profile_xy_mm")
    if not isinstance(raw,list) or len(raw)<4:
        raise ValueError("sector_profile_xy_mm requires at least four [x,y] vertices")
    points=[]
    for i,p in enumerate(raw):
        if not isinstance(p,(list,tuple)) or len(p)!=2:
            raise ValueError(f"sector_profile_xy_mm[{i}] must be [x_mm,y_mm]")
        x,y=_finite(p[0],f"profile[{i}].x"),_finite(p[1],f"profile[{i}].y")
        points.append((x,y))
    if len(set(points))!=len(points):
        raise ValueError("sector profile vertices must be unique")
    area2=sum(points[i][0]*points[(i+1)%len(points)][1]-points[(i+1)%len(points)][0]*points[i][1] for i in range(len(points)))
    if abs(area2)<=1e-10:
        raise ValueError("sector profile must enclose non-zero area")
    _simple_polygon(points)
    pitch=360.0/teeth
    half=pitch/2.0
    radii=[]
    angles=[]
    for x,y in points:
        radius=hypot(x,y)
        if radius<=bore/2.0:
            raise ValueError("sector profile intersects or falls inside the specified central bore")
        angle=degrees(atan2(y,x))
        if abs(angle)>half+1e-7:
            raise ValueError("all sector vertices must lie within +/- half the angular tooth pitch")
        radii.append(radius)
        angles.append(angle)
    # Sector edges must reach both pitch boundaries to close a complete wheel pattern.
    if not any(abs(a+half)<=1e-6 for a in angles) or not any(abs(a-half)<=1e-6 for a in angles):
        raise ValueError("sector profile must include vertices on both +/- half-pitch boundaries")
    center=data.get("wheel_center_xy_mm",[0.0,0.0])
    if not isinstance(center,(list,tuple)) or len(center)!=2:
        raise ValueError("wheel_center_xy_mm must be [x_mm,y_mm]")
    cx,cy=_finite(center[0],"wheel_center_x"),_finite(center[1],"wheel_center_y")
    return {
        "component_id":data["component_id"],
        "configuration_revision":data["configuration_revision"],
        "source_revision":data["source_revision"],
        "evidence_id":data["evidence_id"],
        "profile_definition":data["profile_definition"],
        "tooth_count":teeth,
        "angular_pitch_deg":pitch,
        "thickness_mm":thickness,
        "bore_diameter_mm":bore,
        "wheel_center_xy_mm":[cx,cy],
        "sector_profile_xy_mm":[[x,y] for x,y in points],
        "profile_vertex_count":len(points),
        "minimum_profile_radius_mm":min(radii),
        "maximum_profile_radius_mm":max(radii),
        "status":"validated_input_candidate_only",
        "physical_validation":False,
        "limitations":[
            "profile coordinates must come from controlled engineering evidence; this tool does not synthesize a tooth form",
            "sector replication does not establish correct locking, impulse, drop, draw, safety or pallet compatibility",
            "polygonal approximation does not establish surface finish, curvature, tolerance or manufacturability",
            "no contact, strength, fatigue, friction, lubrication or dynamic analysis is performed",
            "generated solid is a candidate visualization/CAD input only, not an approved C-01 component"
        ]
    }


def generate_openscad(data: dict[str, Any]) -> str:
    model=validate_wheel_input(data)
    points=model["sector_profile_xy_mm"]
    coords=", ".join(f"[{x:.9f}, {y:.9f}]" for x,y in points)
    cx,cy=model["wheel_center_xy_mm"]
    return f'''// C-01 escape-wheel sector pattern — candidate only
// Component: {model["component_id"]}
// Configuration: {model["configuration_revision"]}
// Source: {model["source_revision"]}
// Evidence: {model["evidence_id"]}
// Profile definition: {model["profile_definition"]}
// Tooth count: {model["tooth_count"]} (explicit input; not selected by this generator)
// Physical validation: FALSE
$fn = 96;
tooth_count = {model["tooth_count"]};
wheel_center_x = {cx:.9f};
wheel_center_y = {cy:.9f};
thickness = {model["thickness_mm"]:.9f};
bore_diameter = {model["bore_diameter_mm"]:.9f};
sector_profile = [{coords}];

module escape_wheel_candidate() {{
    translate([wheel_center_x, wheel_center_y, 0])
    difference() {{
        linear_extrude(height=thickness, convexity=10)
            union() {{
                for (i = [0 : tooth_count-1])
                    rotate(i * 360 / tooth_count)
                        polygon(points=sector_profile);
            }}
        translate([0, 0, -0.01])
            cylinder(h=thickness+0.02, d=bore_diameter);
    }}
}}

// Render explicitly in the CAD application; geometry is not design-approved.
escape_wheel_candidate();
'''


def sample_sector_fixture() -> dict[str, Any]:
    """Synthetic software-test geometry only; never a C-01 design default."""
    return {
        "component_id":"TEST-ESCAPE-WHEEL",
        "configuration_revision":"TEST-ONLY",
        "source_revision":"SYNTHETIC-FIXTURE",
        "evidence_id":"UNIT-TEST-NOT-DESIGN-EVIDENCE",
        "profile_definition":"synthetic rectangular sector, not an escapement tooth",
        "tooth_count":12,
        "thickness_mm":0.2,
        "bore_diameter_mm":0.5,
        "wheel_center_xy_mm":[0.0,0.0],
        "sector_profile_xy_mm":[
            [2.0,-15.0],[3.0,-15.0],[3.0,15.0],[2.0,15.0]
        ]
    }
