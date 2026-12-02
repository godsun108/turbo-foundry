"""WP-72K reference-pitch backlash allocation for rack-cutter geometry.

This module converts a pair-level reference-pitch backlash target into
per-member rack-cutter tooth-thickness additions. It is a geometric allocation
basis, not yet an edited WP-72G generated polygon or an operating-clearance
proof. The next integration gate must apply these offsets to the actual rack
flanks/fillets and re-run the full profile and swept-mesh checks.
"""
from __future__ import annotations

from math import isfinite, pi, tan


class WP72KError(ValueError):
    pass


def _finite(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
        raise WP72KError(f"{name} must be finite")
    return float(value)


def allocate_reference_pitch_backlash(*, teeth, profile_shifts,
        target_backlash_mm, module_mm=0.08, pressure_angle_deg=20.0,
        allocation=(0.5, 0.5)):
    """Allocate a pair-level backlash target to two rack cutter members.

    At the reference centre distance, the zero-sum profile-shift pair has
    reference-pitch circular pitch pi*m. Each member's cutter tooth is widened
    by its allocated amount; the generated gear tooth thickness is reduced by
    that same amount. The two allocations therefore sum to the pair-level
    reference-pitch backlash target.

    The cutter's two flank lines move outward by half the member addition each.
    This is a reference-pitch thickness allocation, not a claim that a sampled
    WP-72G polygon has already been regenerated with the offsets.
    """
    if not isinstance(teeth, (tuple, list)) or len(teeth) != 2:
        raise WP72KError("teeth must contain two tooth counts")
    if any(isinstance(z, bool) or not isinstance(z, int) or z < 6 for z in teeth):
        raise WP72KError("tooth counts must be integers >= 6")
    if not isinstance(profile_shifts, (tuple, list)) or len(profile_shifts) != 2:
        raise WP72KError("profile_shifts must contain two values")
    shifts = tuple(_finite(v, f"profile_shift_{i+1}") for i, v in enumerate(profile_shifts))
    if abs(sum(shifts)) > 1e-10:
        raise WP72KError("WP-72K currently requires zero-sum profile shifts")
    if not isinstance(allocation, (tuple, list)) or len(allocation) != 2:
        raise WP72KError("allocation must contain two member fractions")
    weights = tuple(_finite(v, f"allocation_{i+1}") for i, v in enumerate(allocation))
    if any(v < 0 for v in weights) or abs(sum(weights) - 1.0) > 1e-10:
        raise WP72KError("allocation fractions must be nonnegative and sum to one")

    m = _finite(module_mm, "module_mm")
    alpha_deg = _finite(pressure_angle_deg, "pressure_angle_deg")
    target = _finite(target_backlash_mm, "target_backlash_mm")
    if m <= 0 or not 0 < alpha_deg < 45 or target < 0:
        raise WP72KError("module must be positive, pressure angle 0..45 degrees, and target nonnegative")

    alpha = alpha_deg * pi / 180.0
    reference_pitch = pi * m
    members = []
    for index, (z, x, weight) in enumerate(zip(teeth, shifts, weights), start=1):
        baseline = m * (pi / 2.0 + 2.0 * x * tan(alpha))
        addition = target * weight
        resulting = baseline - addition
        if resulting <= 0:
            raise WP72KError(f"member {index} tooth thickness would be non-positive")
        members.append({
            "member": index,
            "teeth": z,
            "profile_shift": x,
            "allocation_fraction": weight,
            "baseline_reference_pitch_tooth_thickness_mm": baseline,
            "rack_cutter_tooth_thickness_addition_mm": addition,
            "rack_cutter_each_flank_outward_offset_mm": addition / 2.0,
            "resulting_reference_pitch_gear_tooth_thickness_mm": resulting,
        })

    total_resulting = sum(row["resulting_reference_pitch_gear_tooth_thickness_mm"] for row in members)
    achieved = reference_pitch - total_resulting
    if abs(achieved - target) > 1e-10:
        raise WP72KError("reference-pitch backlash allocation failed closure")
    return {
        "candidate_id": "C01-WP72K-REFERENCE-PITCH-BACKLASH-ALLOCATION-001",
        "teeth": list(teeth),
        "profile_shifts": list(shifts),
        "module_mm": m,
        "pressure_angle_deg": alpha_deg,
        "reference_center_distance_mm": m * sum(teeth) / 2.0,
        "reference_circular_pitch_mm": reference_pitch,
        "target_reference_pitch_backlash_mm": target,
        "achieved_reference_pitch_backlash_mm": achieved,
        "members": members,
        "status": "REFERENCE_PITCH_BACKLASH_ALLOCATION_CLOSED",
        "scope": "zero_sum_profile_shift_pair_at_reference_center_distance",
        "release_flags": {
            "pair_thickness_budget_closes": True,
            "rack_cutter_flank_offsets_calculated": True,
            "wp72g_profile_regenerated_with_offsets": False,
            "wp72h_swept_mesh_revalidated": False,
            "exact_cad_solid_validation": False,
            "manufacturing_release": False,
        },
    }
