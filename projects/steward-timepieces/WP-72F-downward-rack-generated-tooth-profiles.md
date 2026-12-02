# WP-72F — Downward Rack-Generated Tooth Profiles

**Status:** implementation committed; Foundry CI PR run #2463 completed successfully on commit `32bfc6b054f5cb34808aee494e557fd720665106`.  
**Geometry authority:** provisional sampled 2-D profiles. No manufacturing release.

## Why WP-72F corrects WP-72E

The WP-72E implementation treated the lowest horizontal rack edge as the non-cutting backing edge and generated its envelope from that cutter orientation. A rack tooth used to generate an external gear must instead point downward into the gear blank. The upper base land is non-cutting; the lower tip land and its two tip fillets are active cutting boundaries.

WP-72F therefore supersedes WP-72E for physical gear-profile interpretation. WP-72E remains in the history as an earlier kinematic trace experiment; its candidate traces must not be used as accepted C-01 root geometry.

## Corrected cutter convention

- Gear center lies below the rack pitch line.
- The rack tooth points downward into the gear blank.
- Cutter tip depth uses the gear dedendum coefficient; the cutter base extends above the pitch line by the addendum coefficient.
- Only the two lower tip corners receive the declared cutter-tip radius.
- The upper base land is excluded from the active boundary.
- Rack translation and gear-fixed transformation are explicitly paired:
  - Rack translation: `-r * theta`
  - Gear-fixed point: `R(-theta) * [x-r*theta, y+r]`
  - Envelope condition: `tx*(-x+r*theta)-ty*y = 0`

The cutter-material side is independently classified by transforming offset points on both sides of each generated flank back into the rack frame and testing them against the cutter polygon. The retained gear-material side is reported as the opposite side.

## Generated geometry

`tools/c01_wp72f_tooth.py` now provides:

- A downward-pointing rack cutter with only its two active tip corners filleted
- Exact circular-arc parameterization and tangent directions for the tip fillets
- Rack-to-gear envelope mapping for both flanks, tip fillets, and tip land
- Independent Cartesian base-circle involute comparison
- Root-fillet-to-involute positional join checks
- Closed one-tooth 2-D profile assembly with addendum and root-circle arcs
- Simple-polygon, winding, root-radius, and addendum-radius checks
- Generation across both members of all four C-01 physical mesh instances

## First result: undercut is not hidden

The zero-profile-shift screen distinguishes the pinions from the larger wheels:

| Teeth | Base-circle branch y (mm) | Rack fillet join y (mm) | Result |
|---:|---:|---:|---|
| 10 | approximately -0.0468 | approximately -0.0868 | Undercut risk — reject |
| 12 | approximately -0.0562 | approximately -0.0868 | Undercut risk — reject |
| 40 | approximately -0.1871 | approximately -0.0868 | Valid involute branch screen |
| 60 | approximately -0.2807 | approximately -0.0868 | Valid involute branch screen |

The 10- and 12-tooth zero-shift profiles are deliberately marked `REJECT_UNDERCUT_RISK`. Their fillet-to-flank tangent connection exists geometrically, but it occurs below the valid involute branch. The 40- and 60-tooth candidates pass the independent involute comparison and closed-polygon checks at the declared sampling resolution.

This does not invalidate the earlier positive profile-shift concepts for the small pinions. It means the shifted rack-generation convention still needs to be derived and independently verified; WP-72F does not silently assume that a profile-shift number fixes the issue.

## CI coverage

`tools/test_c01_wp72f_tooth.py` checks:

- Downward cutter orientation and upper-base exclusion
- Opposing-flank cutter material-side classification
- Independent involute agreement for 40- and 60-tooth candidates
- Explicit rejection of 10- and 12-tooth zero-shift undercut
- Closed polygon integrity and root/addendum radii
- All eight members across the four physical mesh instances
- Invalid-input rejection

Foundry CI includes the WP-72F suite.

## Still open

- Derive and verify the rack-generation transformation for positive/negative profile shift, preserving the reference base circle and tooth-thickness convention
- Re-run the 10- and 12-tooth pinions with a verified shifted cutter setup
- Replace sampled 2-D boundaries with a swept cutter/blank Boolean or independently validated equivalent
- Refine phase clearance adaptively and evaluate manufacturing tolerance extremes
- Add axial geometry, material, strength, lubrication, and manufacturing constraints

**WP-72F is a corrected 2-D geometry gate, not a CAD solid or manufacturing release.**
