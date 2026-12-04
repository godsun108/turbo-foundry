# WP-72J — Involute Backlash and Centre-Distance Design Basis

- **Document ID:** SEB-C01-WP-72J
- **Status:** analytical design-basis study; no backlash target selected
- **Predecessors:** WP-72G shifted rack geometry, WP-72H sampled mesh screen, WP-72I exact-predicate spot-check
- **Calculator:** `tools/c01_wp72j_backlash_basis.py`
- **Tests:** `tools/test_c01_wp72j_backlash_basis.py`
- **Receipt:** `tools/report_c01_wp72j.py`

## 1. Why this work package exists

WP-72H shows near-zero nominal sampled boundary gaps and tooth-body interference when centre distance is reduced by 0.005 mm. This is consistent with a zero-backlash reference involute pair: a zero-sum profile-shift allocation preserves the total reference-pitch tooth thickness, so it does not by itself create operating backlash.

The tolerance screen is therefore not merely a pass/fail obstacle. It is exposing that the current nominal geometry has no deliberately specified backlash reserve.

## 2. Analytical model

For an external involute pair with module (m), tooth counts (z_1,z_2), reference pressure angle (alpha), reference centre distance

[
a_0 = \frac{m(z_1+z_2)}{2},
]

and operating centre distance (a), the working pressure angle is

[
\alpha_w = \cos^{-1}\left(\frac{a_0\cos\alpha}{a}\right).
]

For the present zero-sum profile-shift pairs, the ideal transverse circular backlash is

[
j_t = 2a\left[\operatorname{inv}(\alpha_w)-\operatorname{inv}(\alpha)\right],
\qquad
\operatorname{inv}(\theta)=\tan\theta-\theta.
]

At the reference centre distance, (j_t=0). Increasing centre distance produces positive ideal backlash; decreasing it produces negative theoretical backlash and predicts tooth-flank interference.

## 3. WP-72H correlation

The four WP-72H candidates use module 0.080 mm, 20-degree reference pressure angle, and zero-sum profile shifts. The ±0.005 mm centre-distance perturbations are evaluated analytically in WP-72J as well as geometrically in WP-72H.

This is a consistency check, not an independent CAD proof. WP-72J's analytical result describes ideal involute flank kinematics. WP-72H's sampled polygons include rack-generated root transitions and finite sampled geometry.

## 4. Backlash target sweep

WP-72J calculates centre distances corresponding to 1, 2, 3, and 4 micrometres of ideal transverse backlash for each of the four mesh instances.

These are study points only. **No target is selected or approved.** The final target must be chosen with the movement's lubrication, tooth size, material, finishing process, wheel/pinion runout, arbor/bearing play, thermal range, assembly capability, load, and desired efficiency in view.

## 5. Required follow-on gates

1. Select a justified backlash allocation and tolerance budget.
2. Modify the generated tooth geometry to implement the selected backlash—not just the centre distance in the analytical calculator.
3. Re-run WP-72H across a tolerance matrix centred on the selected nominal.
4. Validate analytic curves and swept solids in a reproducible CAD kernel.
5. Assess contact ratio, tip/root clearance, contact stress, root bending, face-width alignment, and dynamic behavior.

WP-72J is not a tooth-profile release, manufacturing tolerance specification, or movement assembly approval.
