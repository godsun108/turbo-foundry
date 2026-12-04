# WP-72D — Profile Integrity and Phase-Resolved Mesh Screen

**Status:** implementation committed; Foundry CI is the verification gate.  
**Authority:** computational screening only. No C-01 gear geometry is selected or released.

## Purpose

WP-72D advances WP-72C from closed sampled outlines to explicit geometric integrity checks. It adds:

1. Simple-polygon validation (finite coordinates, nonzero edges, nonzero area, and non-adjacent segment-crossing rejection).
2. An independent Cartesian-form involute coordinate cross-check against the polar involute construction used by WP-72C.
3. Relative-phase external gear sweeps for minimum, nominal, and maximum declared center distances.
4. Per-phase polygon overlap detection and a bounded sampled boundary-clearance estimate.
5. Automated regression tests and Foundry CI integration.

## Scope and method

- projects/steward-timepieces/tools/c01_wp72d_integrity.py contains the integrity and mesh-screen functions.
- projects/steward-timepieces/tools/test_c01_wp72d_integrity.py covers simple and self-crossing polygons, duplicate adjacent vertices, independent involute agreement for 10/12/40/60 tooth gears, all three center-distance cases, and an obvious-overlap control.
- The involute cross-check independently evaluates the Cartesian base-circle involute and compares it with the polar radius/angle construction. This is a mathematical implementation cross-check, not an external CAD certification.
- External gear motion is represented by theta_b = -(z_a/z_b) * theta_a; one tooth-pair period is sampled. A half-pitch initial angular offset places a tooth center toward the opposing tooth gap.
- Each declared center-distance case is evaluated independently. The tolerance half-width is an explicit input assumption, not a measured supplier capability.
- Clearance uses evenly decimated boundary samples to bound runtime. It is an estimate, not a certified continuous minimum.

## Four C-01 physical mesh instances

| Mesh | Teeth | Nominal center distance |
|---|---:|---:|
| MESH-10-60-A | 10 / 60 | 2.800 mm |
| MESH-12-60 | 12 / 60 | 2.880 mm |
| MESH-10-40 | 10 / 40 | 2.000 mm |
| MESH-10-60-B | 10 / 60 | 2.800 mm |

The values above are the existing WP-71/WP-69 candidate train inputs. A common center-distance tolerance half-width must be treated as a provisional analysis assumption until a controlled tolerance stack is approved. WP-72A's example tolerance budget is illustrative and does not establish supplier process capability.

## Important geometry boundary — rack-generated roots remain open

WP-72D does not claim that the WP-72C radial root connectors are correct trochoids. WP-72B currently produces sampled traces from a declared polygonal rack cutter, but the cutter/tool convention, complementary material-space interpretation, generated boundary closure, and independent validation have not been established sufficiently to promote those traces into the gear root boundary.

Therefore:
- WP-72C radial root connectors remain placeholders.
- WP-72B traces are not substituted as roots.
- No root undercut, fillet stress, or swept-cutter Boolean result is claimed.
- Profile-shift optimization is deliberately deferred until root generation and the mesh checks are based on validated geometry.

## Acceptance interpretation

- SIMPLE_POLYGON_PASS means only that the sampled 2-D perimeter is simple under the stated numerical tolerance.
- INDEPENDENT_FORMULA_AGREEMENT means two mathematical involute parameterizations agree within the stated coordinate tolerance.
- NO_COLLISION_AT_SAMPLED_PHASES means no overlap was found at the discrete sampled phases for that center-distance case. It does not prove continuous-cycle clearance.
- SAMPLED_COLLISION is a rejection signal for the tested candidate and case.
- No passing computational result is a manufacturing, timekeeping, strength, lubrication, or service-life qualification.

## Next gate — WP-72E

1. Freeze and independently verify the rack cutter convention (tool material, pitch line, flank orientation, tip radius, and generating motion).
2. Derive the complete generated tooth boundary, including trochoidal roots, with a second independent geometric check.
3. Replace sampled phase-only screening with adaptive phase refinement and a robust continuous swept-boundary or CAD-kernel intersection check.
4. Reconcile the center-distance and backlash tolerance assumptions with the WP-72A stack and a controlled engineering tolerance budget.
5. Only then conduct a profile-shift allocation study and nominate provisional geometry for CAD review.

**No profile-shift winner, movement fit, or manufacturing release is authorized by WP-72D.**
