# WP-72E — Rack-Generated Root Envelope Traces

**Status:** implementation committed; CI verification pending.  
**Authority:** provisional 2-D cutter-envelope trace generation only. No gear geometry selected or released.

## Objective

WP-72E advances the root-geometry work from WP-72B's complete closed-cutter-perimeter traces to an explicitly identified *active cutting boundary*. It extracts the two rack flanks, rounded cutter-tip corners, and tip land while excluding the non-cutting backing/base edge.

## Implementation

- `tools/c01_wp72e_rack_root.py`
  - Extracts the active open cutter chain from the WP-72A rounded trapezoid.
  - Identifies and excludes the lowest horizontal backing edge.
  - Generates gear-fixed envelope points using rack rolling kinematics:
    - `theta = (x + y*ty/tx) / r`
    - `q = R(-theta) * [x-r*theta, y+r]`
    - `tx*(-x+r*theta)-ty*y = 0`
  - Fails closed for near-vertical active segments where this parameterization is singular.
  - Reports the envelope-condition residual and an independent finite-difference tangent-alignment check.
  - Generates provisional traces for both members of all four C-01 physical mesh instances.
- `tools/test_c01_wp72e_rack_root.py`
  - Verifies backing-edge exclusion, kinematic residual, tangent alignment, singularity rejection, and coverage of all eight gear members.
- Foundry CI includes the WP-72E regression suite.

## Cutter convention

The current input is the WP-72A symmetric rounded trapezoid at module 0.080 mm, pressure angle 20 degrees, addendum coefficient 1.0, dedendum coefficient 1.25, and cutter-tip corner radius coefficient 0.25. These are declared candidate assumptions, not a supplier-standard cutter specification.

The active chain comprises the cutter flanks, the rounded tip corners, and the flat tip land. The lowest horizontal edge is treated as the backing edge and is not used as a cutting boundary.

## What the result establishes

The generated points satisfy the declared rigid rack/gear envelope condition to numerical precision, and the finite-difference check tests whether the generated curve tangent aligns with the transformed cutter tangent. This is an implementation-level kinematic consistency check.

## What remains unproven

- The WP-72A trapezoid and tip radius are still provisional tool geometry.
- The trace is open and sampled; it is not joined to the involute flank or root land.
- No complementary material-side / cutter-blank Boolean subtraction has been performed.
- No complete gear tooth perimeter, swept-solid collision, adaptive continuous-motion clearance, or profile-shift optimization is claimed.
- No strength, stress concentration, lubrication, elastic, thermal, timekeeping, or manufacturing qualification is claimed.

## Next gate — WP-72F

1. Independently verify the cutter's active material side and rack reference convention against a second construction.
2. Establish the correct envelope branch and connect the generated root trace to the involute flank and root land without gaps or self-intersections.
3. Perform swept cutter-versus-blank Boolean validation or an independently verified equivalent.
4. Assemble complete closed gear profiles and validate them with WP-72D integrity checks.
5. Run adaptive phase refinement and robust clearance checks at controlled tolerance-stack extremes.
6. Only after those gates, begin profile-shift allocation and candidate selection.

**WP-72E does not promote the C-01 gears to CAD-validated or manufacturing-ready status.**
