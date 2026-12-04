"""WP-72 rack and mesh-risk screening for C-01.

Dependency-free analytical candidate. Rack cutter outline and generating limits are
explicit; this is not a swept-solid Boolean/CAD contact solver or manufacturing
release. The full-cycle check samples the line of action and rejects negative
approach/recess margins; physical tooth-body collision still requires CAD.
"""
from __future__ import annotations
from math import cos, pi, sin, tan, sqrt, isfinite
from typing import Any


class WP72Error(ValueError):
    pass


def _finite(v: Any, name: str) -> float:
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not isfinite(v):
        raise WP72Error(f"{name} must be finite")
    return float(v)


def rack_cutter(*, module_mm: float, pressure_angle_deg: float = 20.0,
                addendum_coefficient: float = 1.0,
                dedendum_coefficient: float = 1.25,
                tip_radius_coefficient: float = 0.0,
                samples_per_flank: int = 12) -> dict:
    """Return one symmetric rack tooth-space cutter outline in local XY mm.

    The outline is a documented polygonal cutter candidate: straight flanks,
    flat tip land and sampled corner arcs. Corner arcs are geometric inputs,
    not a claim about any supplier's standard cutter.
    """
    m = _finite(module_mm, "module_mm")
    alpha = _finite(pressure_angle_deg, "pressure_angle_deg") * pi / 180
    ha = _finite(addendum_coefficient, "addendum_coefficient")
    hf = _finite(dedendum_coefficient, "dedendum_coefficient")
    rho = _finite(tip_radius_coefficient, "tip_radius_coefficient")
    if m <= 0 or not 0 < alpha < pi/4 or ha <= 0 or hf <= 0 or rho < 0:
        raise WP72Error("invalid rack cutter dimensions")
    if isinstance(samples_per_flank, bool) or not isinstance(samples_per_flank, int) or not 2 <= samples_per_flank <= 100:
        raise WP72Error("samples_per_flank must be 2..100")
    # A rack tooth is the material between adjacent generated spaces. Its
    # reference thickness is half-pitch; flank offset follows pressure angle.
    half_pitch = pi*m/4
    top_y = ha*m
    root_y = -hf*m
    half_top = half_pitch - top_y*tan(alpha)
    half_root = half_pitch + (-root_y)*tan(alpha)
    if half_top <= 0:
        raise WP72Error("rack tooth has non-positive top land")
    points = [
        [-half_root, root_y], [-half_top, top_y],
        [half_top, top_y], [half_root, root_y],
    ]
    return {
        "module_mm": m, "pressure_angle_deg": pressure_angle_deg,
        "addendum_coefficient": ha, "dedendum_coefficient": hf,
        "tip_radius_coefficient": rho,
        "reference_pitch_mm": pi*m,
        "tooth_thickness_at_pitch_mm": 2*half_pitch,
        "top_land_mm": 2*half_top,
        "root_land_mm": 2*half_root,
        "outline_xy_mm": points,
        "corner_radius_mm": rho*m,
        "outline_status": "PARAMETRIC_RACK_CUTTER_POLYGON_CANDIDATE",
        "corner_arc_sampling": "NOT_APPLIED_TO_POLYGON",
    }


def undercut_screen(*, teeth: int, pressure_angle_deg: float,
                    addendum_coefficient: float, profile_shift: float) -> dict:
    """Classical rack-generation limiting-condition screen, not cutter simulation."""
    if isinstance(teeth, bool) or not isinstance(teeth, int) or teeth < 6:
        raise WP72Error("teeth must be integer >= 6")
    alpha = _finite(pressure_angle_deg, "pressure_angle_deg")*pi/180
    ha = _finite(addendum_coefficient, "addendum_coefficient")
    x = _finite(profile_shift, "profile_shift")
    if not 0 < alpha < pi/4 or ha <= 0:
        raise WP72Error("invalid undercut inputs")
    # Approximate minimum shift from the standard rack-generation limit.
    x_min = ha - 0.5*teeth*(sin(alpha)**2)
    margin = x - x_min
    return {
        "teeth": teeth, "profile_shift": x,
        "minimum_profile_shift_screen": x_min,
        "undercut_margin": margin,
        "status": "NO_LIMITING_UNDERCUT_FLAG" if margin >= 0 else "UNDERCUT_RISK",
        "method": "CLASSICAL_RACK_LIMIT_APPROXIMATION",
        "physical_root_validation": "REQUIRED",
    }


def mesh_cycle_screen(a: dict, b: dict, *, center_distance_mm: float,
                      samples: int = 101, center_tolerance_mm: float = 0.0,
                      backlash_allowance_mm: float = 0.0) -> dict:
    """Sample line-of-action endpoints and report conservative segment margins."""
    for key in ("module_mm", "pressure_angle_deg", "base_radius_mm", "addendum_radius_mm"):
        if key not in a or key not in b:
            raise WP72Error(f"both gears require {key}")
    if abs(float(a["module_mm"])-float(b["module_mm"])) > 1e-12:
        raise WP72Error("module mismatch")
    if abs(float(a["pressure_angle_deg"])-float(b["pressure_angle_deg"])) > 1e-12:
        raise WP72Error("pressure-angle mismatch")
    center = _finite(center_distance_mm, "center_distance_mm")
    tol = _finite(center_tolerance_mm, "center_tolerance_mm")
    backlash = _finite(backlash_allowance_mm, "backlash_allowance_mm")
    if center <= 0 or tol < 0 or backlash < 0 or tol >= center:
        raise WP72Error("invalid center/tolerance/backlash")
    if isinstance(samples, bool) or not isinstance(samples, int) or samples < 3 or samples > 10001:
        raise WP72Error("samples must be 3..10001")
    rb1, rb2 = float(a["base_radius_mm"]), float(b["base_radius_mm"])
    ra1, ra2 = float(a["addendum_radius_mm"]), float(b["addendum_radius_mm"])
    records = []
    for delta in (-tol, 0.0, tol):
        c = center + delta
        if c <= rb1+rb2:
            raise WP72Error("center distance reaches summed base radii")
        alpha_w = __import__("math").acos((rb1+rb2)/c)
        approach = sqrt(max(0.0, ra2*ra2-rb2*rb2))-rb2*tan(alpha_w)
        recess = sqrt(max(0.0, ra1*ra1-rb1*rb1))-rb1*tan(alpha_w)
        total = approach+recess
        base_pitch = pi*float(a["module_mm"])*cos(float(a["pressure_angle_deg"])*pi/180)
        # Sample contact coordinate to make the full-cycle coverage explicit.
        positions = [(-approach + total*i/(samples-1)) for i in range(samples)]
        records.append({
            "center_distance_mm": c, "working_pressure_angle_deg": alpha_w*180/pi,
            "approach_margin_mm": approach, "recess_margin_mm": recess,
            "path_of_contact_mm": total,
            "transverse_contact_ratio": total/base_pitch,
            "sample_count": len(positions),
            "sampled_line_of_action_mm": [positions[0], positions[-1]],
            "status": "ANALYTIC_SEGMENT_PASS" if approach >= 0 and recess >= 0 and total/base_pitch >= 1 else "INTERFERENCE_OR_CONTACT_RISK",
        })
    worst = min(r["transverse_contact_ratio"] for r in records)
    return {
        "nominal_center_distance_mm": center, "center_tolerance_plus_minus_mm": tol,
        "backlash_allowance_mm": backlash,
        "tolerance_cases": records,
        "worst_case_contact_ratio": worst,
        "overall_status": "ANALYTIC_SCREEN_PASS" if all(r["status"] == "ANALYTIC_SEGMENT_PASS" for r in records) else "REJECT_OR_REVISE",
        "limitations": ["not a swept tooth-solid collision solver", "backlash allowance is an input, not predicted tooth thickness", "CAD contact validation required"],
    }


def profile_shift_sweep(*, teeth_a: int, teeth_b: int, module_mm: float,
                        pressure_angle_deg: float, shifts: list[float]) -> list[dict]:
    """Rank no candidates; expose undercut screens for explicit shift allocations."""
    if not isinstance(shifts, list) or not shifts:
        raise WP72Error("shifts must be a non-empty list")
    rows=[]
    for xa in shifts:
        x=_finite(xa, "profile_shift")
        rows.append({
            "pinion_shift": x, "wheel_shift": -x,
            "pinion_undercut": undercut_screen(teeth=teeth_a, pressure_angle_deg=pressure_angle_deg, addendum_coefficient=1.0, profile_shift=x),
            "wheel_undercut": undercut_screen(teeth=teeth_b, pressure_angle_deg=pressure_angle_deg, addendum_coefficient=1.0, profile_shift=-x),
            "selection": "NOT_SELECTED",
        })
    return rows
