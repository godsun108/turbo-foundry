# WP-72R — Adaptive Full-Planform Phase Refinement

Status: implemented on the feature branch; full Foundry CI validation pending.

## Objective

WP-72Q found no interference at its 48 uniformly spaced phase samples for all 16 source mesh/backlash cases. Its smallest sampled clearance was approximately 0.47 µm. WP-72R refines the phase neighborhood around the global minimum found for each individual case.

## Method

1. Regenerate each actual WP-72L backlash-adjusted rack profile.
2. Run the WP-72Q full-circumference 2-D planform at 48 uniform intervals over one pinion tooth pitch.
3. Preserve every coarse full-cycle phase pose.
4. Around that case's minimum-gap phase, add a wrapped local phase grid with 17 points across a window initially extending one coarse phase interval on either side.
5. Recenter on the best phase in the local window and shrink the half-window to the preceding local grid spacing.
6. Repeat for three refinement levels, retaining all previous samples and reporting successive global minimum-gap changes.

The default local refinement spacings contract by a factor of eight at each level. All tooth polygons, all cross-wheel tooth pairs, and both root disks continue to be checked at every added phase pose.

## Interpretation

The reported convergence tolerance is an empirical stopping criterion for changes in the sampled global minimum. It is not a mathematical error bound. A stable sampled minimum does not prove that no smaller gap or collision exists between samples. A refinement window that finds its minimum at its boundary is marked boundary-limited and remains unresolved.

The minimum feature pair and phase are tracked so that a changing contact-neighborhood or an unstable sampled minimum remains visible.

## Scope limits

WP-72R is a full-circumference sampled 2-D polygonal planform screen. It does not establish continuous-phase collision-free motion, exact analytic CAD validity, 3-D axial/hub/web/arbor clearance, bearing or arbor deflection, runout, production tolerance stack, contact stress, lubrication, wear, or manufacturing acceptance.

No CAD dependency is installed. No mesh/backlash candidate is selected or frozen. No manufacturing drawing, procurement, supplier action, or release is authorized.
