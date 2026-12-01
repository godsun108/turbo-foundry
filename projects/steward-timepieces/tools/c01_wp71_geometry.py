"""WP-71 involute profile and mesh screening for the C-01 WP-69 train.

This is a transparent analytical 2-D screening tool. It is NOT a rack-envelope
generator, full cutter simulation, strength model, CAD solid, or manufacturing
release. In particular, root fillets and rack-generated undercut must be
verified with an independently specified cutter/rack model before acceptance.
"""
from __future__ import annotations
from math import acos, atan2, cos, isfinite, pi, sin, sqrt, tan
from typing import Any


class GeometryError(ValueError):
    pass


def _pos(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value) or value <= 0:
        raise GeometryError(f"{name} must be finite and positive")
    return float(value)


def _finite(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
        raise GeometryError(f"{name} must be finite")
    return float(value)


def gear(*, module_mm: float, teeth: int, pressure_angle_deg: float = 20.0,
         addendum_coefficient: float = 1.0, dedendum_coefficient: float = 1.25,
         profile_shift: float = 0.0, evidence_id: str, source_revision: str) -> dict:
    m = _pos(module_mm, "module_mm")
    if isinstance(teeth, bool) or not isinstance(teeth, int) or teeth < 6:
        raise GeometryError("teeth must be an integer >= 6 for this screening tool")
    alpha_deg = _finite(pressure_angle_deg, "pressure_angle_deg")
    if not 0 < alpha_deg < 45:
        raise GeometryError("pressure angle must be between 0 and 45 degrees")
    ha = _pos(addendum_coefficient, "addendum_coefficient")
    hf = _pos(dedendum_coefficient, "dedendum_coefficient")
    x = _finite(profile_shift, "profile_shift")
    if not evidence_id or not source_revision:
        raise GeometryError("evidence_id and source_revision are required")
    alpha = alpha_deg*pi/180
    rp = m*teeth/2
    rb = rp*cos(alpha)
    ra = rp + m*(ha+x)
    rf = rp - m*(hf-x)
    if ra <= rb or rf <= 0:
        raise GeometryError("invalid addendum/base or root radius relationship")
    alpha_tip = acos(rb/ra)
    inv = lambda a: tan(a)-a
    # Tooth thickness at pitch circle, with profile shift; involute thickness
    # correction evaluated at the addendum circle.
    half_angle_tip = pi/(2*teeth) + 2*x*tan(alpha)/teeth + inv(alpha) - inv(alpha_tip)
    tip_thickness = 2*ra*half_angle_tip
    if tip_thickness <= 0:
        tip_status = "INVALID_NONPOSITIVE"
    elif tip_thickness < 0.1*m:
        tip_status = "WARNING_THIN_TIP_BELOW_0_1_MODULE"
    else:
        tip_status = "POSITIVE_SCREEN_ONLY"
    return {
        "teeth": teeth, "module_mm": m, "pressure_angle_deg": alpha_deg,
        "profile_shift": x, "pitch_radius_mm": rp, "base_radius_mm": rb,
        "addendum_radius_mm": ra, "root_radius_mm": rf,
        "tip_thickness_mm": tip_thickness, "tip_status": tip_status,
        "minimum_teeth_zero_shift_20deg_full_depth": 2/(sin(alpha)**2),
        "evidence_id": evidence_id, "source_revision": source_revision,
    }


def involute_flank(g: dict, samples: int = 24) -> list[list[float]]:
    """One flank, base circle to addendum circle, in local XY millimetres."""
    if isinstance(samples, bool) or not isinstance(samples, int) or samples < 2 or samples > 500:
        raise GeometryError("samples must be an integer from 2 to 500")
    rb, ra = g["base_radius_mm"], g["addendum_radius_mm"]
    tmax = sqrt((ra/rb)**2-1)
    points = []
    for i in range(samples):
        t = tmax*i/(samples-1)
        points.append([rb*(cos(t)+t*sin(t)), rb*(sin(t)-t*cos(t))])
    return points


def mesh_screen(a: dict, b: dict, center_distance_mm: float | None = None) -> dict:
    for key in ("module_mm", "pressure_angle_deg", "base_radius_mm", "addendum_radius_mm", "root_radius_mm"):
        if key not in a or key not in b:
            raise GeometryError(f"both gears require {key}")
    if abs(a["module_mm"]-b["module_mm"]) > 1e-12:
        raise GeometryError("mesh modules must match")
    if abs(a["pressure_angle_deg"]-b["pressure_angle_deg"]) > 1e-12:
        raise GeometryError("mesh pressure angles must match")
    z1, z2 = a["teeth"], b["teeth"]
    center = center_distance_mm or (a["module_mm"]*(z1+z2)/2)
    center = _pos(center, "center_distance_mm")
    rb1, rb2 = a["base_radius_mm"], b["base_radius_mm"]
    ra1, ra2 = a["addendum_radius_mm"], b["addendum_radius_mm"]
    if center <= rb1+rb2:
        raise GeometryError("center distance must exceed summed base radii")
    alpha_w = acos((rb1+rb2)/center)
    base_pitch = pi*a["module_mm"]*cos(a["pressure_angle_deg"]*pi/180)
    path_approach = sqrt(max(0.0, ra2*ra2-rb2*rb2)) - rb2*tan(alpha_w)
    path_recess = sqrt(max(0.0, ra1*ra1-rb1*rb1)) - rb1*tan(alpha_w)
    path_total = path_approach + path_recess
    # Base-circle reach check: each addendum must reach the involute start
    # region of the opposing member. A negative segment is a geometric warning.
    return {
        "center_distance_mm": center,
        "working_pressure_angle_deg": alpha_w*180/pi,
        "base_pitch_mm": base_pitch,
        "path_approach_mm": path_approach,
        "path_recess_mm": path_recess,
        "path_of_contact_mm": path_total,
        "transverse_contact_ratio": path_total/base_pitch,
        "approach_segment_status": "POSITIVE" if path_approach >= 0 else "INTERFERENCE_RISK",
        "recess_segment_status": "POSITIVE" if path_recess >= 0 else "INTERFERENCE_RISK",
        "contact_ratio_status": "POSITIVE_SCREEN_ONLY" if path_total/base_pitch > 1 else "BELOW_ONE",
        "rack_generation_status": "NOT_PERFORMED",
        "root_fillet_status": "NOT_DEFINED",
    }


def candidate_coordinates() -> dict:
    """Local train graph coordinates from WP-69 pair distances; not package fit."""
    # Source -> 10:60 -> compound 12:60 -> 10:40 -> 10:60.
    return {
        "coordinate_frame": "local_xy_mm_arbitrary_origin",
        "arbors": [
            {"arbor_id":"C01-CHRONO-SECONDS-ARBOR","x_mm":0.0,"y_mm":0.0},
            {"arbor_id":"C01-MINUTE-INTERMEDIATE-ARBOR","x_mm":2.8,"y_mm":0.0},
            {"arbor_id":"C01-MINUTE-REGISTER-ARBOR","x_mm":5.68,"y_mm":0.0},
            {"arbor_id":"C01-HOUR-INTERMEDIATE-ARBOR","x_mm":7.68,"y_mm":0.0},
            {"arbor_id":"C01-HOUR-REGISTER-ARBOR","x_mm":7.68,"y_mm":2.8},
        ],
        "meshes": [
            {"mesh_id":"MESH-10-60-A","arbor_a":"C01-CHRONO-SECONDS-ARBOR","arbor_b":"C01-MINUTE-INTERMEDIATE-ARBOR","center_distance_mm":2.8},
            {"mesh_id":"MESH-12-60","arbor_a":"C01-MINUTE-INTERMEDIATE-ARBOR","arbor_b":"C01-MINUTE-REGISTER-ARBOR","center_distance_mm":2.88},
            {"mesh_id":"MESH-10-40","arbor_a":"C01-MINUTE-REGISTER-ARBOR","arbor_b":"C01-HOUR-INTERMEDIATE-ARBOR","center_distance_mm":2.0},
            {"mesh_id":"MESH-10-60-B","arbor_a":"C01-HOUR-INTERMEDIATE-ARBOR","arbor_b":"C01-HOUR-REGISTER-ARBOR","center_distance_mm":2.8},
        ],
        "layout_status": "KINEMATIC_GRAPH_COORDINATES_ONLY",
        "package_collision_check": "NOT_PERFORMED",
        "axial_layers": "UNASSIGNED",
        "bridge_and_pivot_support": "UNASSIGNED",
    }


if __name__ == "__main__":
    import json
    pairs = [(10,60,.45,-.45),(12,60,.45,-.45),(10,40,.45,-.45)]
    result = {"candidate_id":"C01-WP71-ANALYTICAL-SCREEN-001","status":"provisional_not_selected","pairs":[],"coordinates":candidate_coordinates()}
    for za,zb,xa,xb in pairs:
        ga=gear(module_mm=.08,teeth=za,profile_shift=xa,evidence_id="ASSUMPTION-WP70-SHIFT",source_revision="WP71-A")
        gb=gear(module_mm=.08,teeth=zb,profile_shift=xb,evidence_id="ASSUMPTION-WP70-SHIFT",source_revision="WP71-A")
        mesh=mesh_screen(ga,gb)
        result["pairs"].append({"teeth":[za,zb],"gear_a":ga,"gear_b":gb,"mesh":mesh,
                                "flank_a_xy_mm":involute_flank(ga),"flank_b_xy_mm":involute_flank(gb)})
    print(json.dumps(result,indent=2))
