# WP-72G — Shifted Rack Generation and C-01 Pinion Recovery

- **Document ID:** SEB-C01-WP-72G
- **Status:** provisional 2-D geometry gate passed; Foundry CI run #2481 succeeded on commit `1c924d1dfc59ec65fe0202374f2bfdad22a42a46`
- **Predecessor:** WP-72F downward rack-generated profiles
- **Executable model:** `tools/c01_wp72g_shifted_rack.py`
- **Tests:** `tools/test_c01_wp72g_shifted_rack.py`
- **Authority:** sampled 2-D tooth candidates and analytical mesh screening only

## 1. Purpose

Derive a profile-shifted rack-generation transformation that preserves the reference base circle, then test whether the WP-72F 10- and 12-tooth zero-shift undercut cases can be recovered without concealing the root-to-involute transition.

WP-72G does not promote the WP-72F zero-shift pinion profiles. It creates a separate shifted candidate family.

## 2. Shifted generating transformation

Let:

- (m) be module;
- (z) be tooth count;
- (r=mz/2) be reference pitch radius;
- (x) be dimensionless profile shift;
- ((X,Y)) be a rack-cutter point relative to the rack datum;
- ((t_x,t_y)) be its unit tangent;
- (	heta) be the rolling parameter.

The shifted rack datum is displaced by (xm) in the radial direction. The gear-fixed point is:

[
q=R(-\theta)
\begin{bmatrix}
X-r\theta\\
Y+r+xm
\end{bmatrix}
]

The envelope condition gives:

[
\theta=\frac{X+(Y+xm)t_y/t_x}{r}
]

The implementation applies this transformation to both straight rack flanks and the two rounded cutter-tip arcs. The inverse map used by the cutter-material-side test subtracts (r+xm) from the gear-fixed radial coordinate before testing the original cutter polygon.

**Base-circle invariant:**

[
r_b=r\cos\alpha
]

Profile shift changes tooth thickness and addendum/root radii; it does not change the reference pitch radius or reference base circle.

The generated base-point phase remains:

[
\phi=-\frac{\pi}{2}-\frac{\pi}{z}
]

The shift term is carried in the independently derived shifted half-tooth angle at the base circle, rather than being added a second time to the profile phase:



[
\beta_b=\frac{\pi}{2z}
+\frac{2x\tan\alpha}{z}
+\tan\alpha-\alpha
]

## 3. Root-branch / undercut gate

WP-72F reports a rack fillet-to-flank tangent ordinate of approximately (-0.0868\,\text{mm}) for the current (m=0.080\,\text{mm}), (20^\circ), rounded-rack candidate.

With the shifted rack datum, the base-circle branch ordinate in rack coordinates is:

[
Y_b=-r\sin^2\alpha-xm
]

A root-fillet join is rejected as undercut when:

[
Y_{join}<Y_b
]

This is a direct comparison between the generated root transition and the valid involute branch—not a tooth-count-only heuristic.

For the current cutter and module, the resulting screening thresholds are approximately:

| Pinion | Zero-shift base branch | Derived minimum shift | WP-72G test candidate |
|---:|---:|---:|---:|
| 10 teeth | (-0.0468\,\text{mm}) | (+0.50) | (+0.55) |
| 12 teeth | (-0.0562\,\text{mm}) | (+0.3825) | (+0.45) |

These are model-derived candidate values, not selected design values. The small positive margins make cutter-tip radius, tolerances, and swept-solid verification especially important.

## 4. C-01 shift allocation under test

The first allocation uses zero-sum shifts per mesh to preserve the nominal reference centre distances:

| Mesh | Pinion shift | Mating wheel shift | Centre distance |
|---|---:|---:|---:|
| 10:60 A | +0.55 | -0.55 | 2.800 mm |
| 12:60 | +0.45 | -0.45 | 2.880 mm |
| 10:40 | +0.55 | -0.55 | 2.000 mm |
| 10:60 B | +0.55 | -0.55 | 2.800 mm |

This is a candidate allocation only. It must be rebalanced if tooth-tip thickness, root strength, contact ratio, clearance, or packaging requires it.

## 5. Verification requirements

The WP-72G automated suite checks:

1. Reference pitch and base-circle invariance under shift.
2. Generated straight-flank agreement with an independent Cartesian involute.
3. Explicit rejection of the 10- and 12-tooth zero-shift profiles.
4. Positive-shift recovery of both small-pinion root branches.
5. Root-fillet / involute positional continuity.
6. Opposing-flank cutter-material-side classification.
7. Closed, simple 2-D tooth polygons and declared root/addendum radii.
8. All four C-01 mesh instances, including line-of-action contact ratio and radial tip-to-mate-root clearance screens.
9. Fail-closed behavior for invalid inputs and non-zero-sum nominal-centre shift pairs.

### Automated result — provisional 2-D gate

Foundry CI run **#2481** completed successfully on commit `1c924d1dfc59ec65fe0202374f2bfdad22a42a46`. The complete C-01 regression command ran **104 tests; all passed**, including all six WP-72G tests.

- 10-tooth pinion at +0.55: shifted root branch and involute join pass.
- 12-tooth pinion at +0.45: shifted root branch and involute join pass.
- 40-tooth wheel at -0.55: shifted flank and root connection pass.
- 60-tooth wheel at -0.55 and -0.45: both distinct shifted profiles pass.
- Five unique gear profiles are therefore generated across the four mesh instances.
- All four nominal mesh screens pass with positive approach/recess paths, transverse contact ratio above 1, and approximately 0.020 mm nominal radial tip-to-mate-root clearance on each side.

The nominal transverse contact-ratio screens are approximately 1.3899 for each 10:60 instance, 1.4664 for 12:60, and 1.3804 for 10:40. The 0.020 mm radial clearance is a nominal geometric screen only—not a tolerance allowance or proof of continuous tooth-body clearance.

## 6. Limits and next gate

The mesh calculation is an analytical line-of-action and radial tip/root screen. It is not a swept-tooth-body collision solver. The profiles remain sampled 2-D curves.

Still required before any manufacturing claim:

- exact swept cutter/blank Boolean or independently validated solid equivalent;
- continuous phase collision/interference analysis for each mesh;
- adaptive clearance and backlash analysis over centre-distance and profile tolerances;
- root stress, tooth strength, material, heat treatment, lubrication, wear, and efficiency work;
- axial geometry, arbor/pivot dimensions, bridge support, and movement-package fit.

**WP-72G can pass only as a provisional shifted 2-D geometry gate. No CAD-solid, physical-movement, supplier, or manufacturing release is authorized.**
