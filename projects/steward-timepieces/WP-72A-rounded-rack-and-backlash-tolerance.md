# WP-72A — Rounded Rack Cutter and Backlash Tolerance Budget

**Status:** implemented analytical geometry utility; not a complete generated gear or interference release.  
**Parent:** WP-72 / C-01 chronograph train.

## Delivered

- A tangent circular-fillet construction for every convex corner of the declared rack-tooth polygon.
- A rack-cutter wrapper that applies the configured physical corner radius (module-scaled) and returns sampled arc coordinates.
- An explicit transverse backlash tolerance budget separating both gear tooth-thickness tolerances, center-distance effect, both radial runout effects, and cumulative pitch error.
- Separate worst-case arithmetic and root-sum-square (RSS) bands, with negative worst-case backlash rejected.
- Dedicated regression tests wired into Foundry CI.

## Engineering interpretation

The fillet utility constructs true circular arcs tangent to the input polygon edges. It only rounds the declared trapezoidal rack-tooth polygon; it does **not** compute the rack's rolling envelope into a gear tooth space. The rack cutter polygon also remains a simplified declared cutter form, not a supplier-qualified hob specification.

The backlash budget is first-order transverse rigid-geometry accounting. All tolerance magnitudes are explicit inputs. The RSS result assumes independent centered distributions and is not a guaranteed production bound. No supplier tolerances, runout limits, tooth-thickness limits, thermal coefficients, elastic deflection, wear, or lubrication data have been established. Therefore the numerical example is a demonstration fixture, not a C-01 tolerance allocation.

## Remaining gates before claiming a complete WP-72 geometry result

1. Implement and independently validate the rack rolling-envelope transformation that generates both involute flanks and the root trochoid from the same cutter geometry.
2. Generate closed gear-tooth solids and run full-cycle swept-body collision tests for all four physical mesh instances (10:60 A, 12:60, 10:40, 10:60 B), including center-distance extremes and phase sweep.
3. Derive profile-shift allocation from those generated profiles and actual root/tip clearances; do not infer selection from the classical undercut screen alone.
4. Replace demonstration tolerance inputs with controlled requirements and supplier/process capability data; include axial/radial bearing clearance, thermal and elastic effects where relevant.
5. Reconcile the resulting gear geometry with common-envelope package, arbors, plates, bridges, chronograph and calendar layers.

## Decision

WP-72A closes two specific WP-72 gaps—actual circular corner arcs on the declared rack polygon and a transparent backlash tolerance budget. It does **not** close rolling-envelope gear generation or swept tooth-body collision. All geometry and tolerance values remain provisional; no profile shift, gear form, or manufacturing release is selected.
