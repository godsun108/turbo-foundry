# WP-72 — C-01 Rack Geometry and Mesh Interference Screening

- **Document ID:** SEB-C01-WP-72
- **Revision:** A — initial analytical implementation
- **Status:** Provisional screening; no cutter, gear geometry, shift, or tolerance selected
- **Predecessor:** WP-71 involute profile and arbor coordinate screen
- **Executable model:** `tools/c01_wp72_rack.py`
- **Tests:** `tools/test_c01_wp72_rack.py`
- **Candidate data:** `data/c01-wp72-rack-screen-001.json`

## 1. Purpose and boundary

WP-72 advances the WP-71 involute screen by defining a parameterized rack-cutter outline, applying a classical rack-generation undercut-limit screen, sampling the line of action at nominal and tolerance-offset center distances, and exposing profile-shift allocations for comparison.

This is deliberately an analytical screening package. It does **not** claim a complete swept cutter-envelope gear solid, trochoidal root fillet, tooth-body Boolean collision proof, predicted backlash from flank thickness, elastic deflection, strength, or manufacturing acceptance. The rack outline is a four-vertex trapezoidal candidate; the cutter corner-radius input is recorded but a true corner arc/envelope has not yet been applied. Those are explicit WP-72 residuals, not silently inferred results.

## 2. Rack cutter basis

The model parameterizes module, pressure angle, addendum, dedendum, and cutter-tip radius. It reports pitch, tooth thickness at pitch, top land, root land, and a local XY rack-tooth outline. The provisional inputs inherited for comparability are module 0.080 mm, pressure angle 20°, addendum coefficient 1.00, dedendum coefficient 1.25, and cutter-tip radius coefficient 0.25. None is an approved C-01 requirement or supplier cutter specification.

## 3. Undercut screen

For a standard rack-generation limiting-condition approximation, the model reports a minimum profile-shift screen and margin for each tooth count. The 10-tooth pinion is evaluated at multiple positive shifts; the mating wheel receives the opposite shift in the comparison set. A non-negative analytical margin removes only this particular limiting-condition flag. It does not prove a physically acceptable generated root or flank.

## 4. Mesh-cycle and tolerance screen

Each mesh is evaluated at minimum, nominal, and maximum center distance. At each case the model calculates working pressure angle, approach and recess path margins, total path of contact, and transverse contact ratio. The line of action is sampled at the requested number of points so the cycle coverage is explicit and reproducible.

Backlash is recorded as a separately supplied allowance. It is not predicted from the actual tooth-thickness tolerances in this revision. Negative approach/recess margin or contact ratio below one is a reject/revise condition. Passing is an analytical segment screen only; it is not a full tooth-body interference proof.

## 5. Candidate train coverage

The candidate JSON covers the four physical mesh instances in the WP-69 train: 10:60, 12:60, 10:40, and the repeated 10:60 mesh. Inputs remain provisional. No candidate is selected or ranked.

## 6. Verification

Automated tests cover rack outline dimensions, undercut-screen sensitivity, three center-distance cases and line-of-action sample count, non-selection of profile-shift candidates, and fail-closed invalid inputs. CI invokes this test suite alongside the WP-71, calendar, month, integrated-layout, and platform-registry regressions.

## 7. Residual engineering work

1. Implement exact rack-cutter corner arcs and the rolling-envelope transform to generate the complete gear flank/root trochoid.
2. Validate root fillet and undercut against independent CAD or an independently implemented envelope solver.
3. Build closed tooth solids and perform full-cycle swept-body collision checks for all four mesh instances.
4. Derive backlash from tooth-thickness, center-distance, runout, and manufacturing tolerances; report worst-case and statistical stacks separately.
5. Evaluate material, torque, tooth strength, friction, wear, efficiency, and supplier process limits.
6. Reconcile the geometry with the common-envelope plate, calendar, chronograph, axial stack, pivots, and service access.

## 8. Decision

WP-72 establishes a reproducible rack parameterization and first analytical risk screen. It does not establish interference-free operation or manufacturing readiness. All gear, cutter, profile-shift, backlash, and tolerance choices remain provisional; no geometry is selected or released.
