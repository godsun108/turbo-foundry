"""WP-72J analytical operating backlash basis for zero-sum external gear pairs.

Uses standard involute working-pressure-angle geometry. It is a design-basis
calculator, not a replacement for WP-72H polygon sweeps or CAD solid checks.
"""
from __future__ import annotations
from math import acos, cos, isfinite, pi, tan


class WP72JError(ValueError):
    pass


def _finite(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
        raise WP72JError(f"{name} must be finite")
    return float(value)


def involute(angle_rad):
    return tan(angle_rad) - angle_rad


def operating_backlash(*, teeth, module_mm=0.08, center_distance_mm,
                       pressure_angle_deg=20.0, profile_shifts=(0.0, 0.0)):
    if not isinstance(teeth, (tuple, list)) or len(teeth) != 2:
        raise WP72JError("teeth must contain two tooth counts")
    if any(isinstance(z, bool) or not isinstance(z, int) or z < 6 for z in teeth):
        raise WP72JError("tooth counts must be integers >= 6")
    if not isinstance(profile_shifts, (tuple, list)) or len(profile_shifts) != 2:
        raise WP72JError("profile_shifts must contain two values")
    x1, x2 = (_finite(profile_shifts[0], "profile_shift_1"),
              _finite(profile_shifts[1], "profile_shift_2"))
    if abs(x1 + x2) > 1e-10:
        raise WP72JError("WP-72J baseline currently requires zero-sum profile shifts")
    m = _finite(module_mm, "module_mm")
    a = _finite(center_distance_mm, "center_distance_mm")
    alpha_deg = _finite(pressure_angle_deg, "pressure_angle_deg")
    if m <= 0 or a <= 0 or not 0 < alpha_deg < 45:
        raise WP72JError("invalid module, centre distance, or pressure angle")
    z1, z2 = teeth
    a0 = m * (z1 + z2) / 2.0
    alpha = alpha_deg * pi / 180.0
    base_sum = a0 * cos(alpha)
    if a < base_sum:
        raise WP72JError("working centre distance is below the summed base radii")
    alpha_w = acos(max(-1.0, min(1.0, base_sum / a)))
    # For a zero-sum profile-shift pair, the reference-pitch tooth-thickness
    # terms cancel the working circular-pitch scale factor. The remaining
    # transverse backlash is 2*a*(inv(alpha_w)-inv(alpha)).
    backlash = 2.0 * a * (involute(alpha_w) - involute(alpha))
    return {
        "teeth": [z1, z2],
        "module_mm": m,
        "reference_center_distance_mm": a0,
        "center_distance_mm": a,
        "center_offset_mm": a - a0,
        "reference_pressure_angle_deg": alpha_deg,
        "working_pressure_angle_deg": alpha_w * 180.0 / pi,
        "profile_shifts": [x1, x2],
        "transverse_backlash_mm": backlash,
        "transverse_backlash_um": backlash * 1000.0,
        "interpretation": (
            "POSITIVE_BACKLASH" if backlash > 1e-12 else
            "NEGATIVE_BACKLASH_INTERFERENCE" if backlash < -1e-12 else
            "ZERO_BACKLASH_REFERENCE"
        ),
        "scope": "analytical_involute_pair_zero_sum_profile_shift_baseline",
    }


def center_distance_for_backlash(*, teeth, target_backlash_mm,
                                 module_mm=0.08, pressure_angle_deg=20.0,
                                 profile_shifts=(0.0, 0.0)):
    target = _finite(target_backlash_mm, "target_backlash_mm")
    if target < 0:
        raise WP72JError("target_backlash_mm must be nonnegative")
    if not isinstance(teeth, (tuple, list)) or len(teeth) != 2:
        raise WP72JError("teeth must contain two tooth counts")
    if any(isinstance(z, bool) or not isinstance(z, int) or z < 6 for z in teeth):
        raise WP72JError("tooth counts must be integers >= 6")
    z1, z2 = teeth
    module = _finite(module_mm, "module_mm")
    if module <= 0:
        raise WP72JError("module_mm must be positive")
    a0 = module * (z1 + z2) / 2.0
    if target == 0:
        return operating_backlash(teeth=teeth, module_mm=module_mm,
            center_distance_mm=a0, pressure_angle_deg=pressure_angle_deg,
            profile_shifts=profile_shifts)
    lo, hi = a0, a0 + max(0.01, a0 * 0.01)
    def evaluate(distance):
        return operating_backlash(teeth=teeth, module_mm=module_mm,
            center_distance_mm=distance, pressure_angle_deg=pressure_angle_deg,
            profile_shifts=profile_shifts)["transverse_backlash_mm"]
    while evaluate(hi) < target:
        hi = a0 + 2.0 * (hi - a0)
        if hi - a0 > a0:
            raise WP72JError("target backlash could not be bracketed")
    for _ in range(80):
        mid = (lo + hi) / 2.0
        if evaluate(mid) < target:
            lo = mid
        else:
            hi = mid
    result = operating_backlash(teeth=teeth, module_mm=module_mm,
        center_distance_mm=(lo + hi) / 2.0,
        pressure_angle_deg=pressure_angle_deg,
        profile_shifts=profile_shifts)
    result["target_backlash_mm"] = target
    result["target_backlash_um"] = target * 1000.0
    result["center_distance_solution_status"] = "ANALYTICAL_TARGET_SOLVED"
    return result
