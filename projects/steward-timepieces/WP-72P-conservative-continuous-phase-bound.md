# WP-72P — Conservative Continuous-Phase Clearance Bound

Status: implemented for CI evaluation; engineering disposition pending report.

## Purpose

WP-72O refines the centre-distance boundary on a discrete phase grid. WP-72P adds a conservative interval bound over the complete phase cycle for the **three-tooth local mesh patch** represented by the supplied backlash-adjusted 2-D polygon profiles.

## Method

For each sampled phase, WP-72H computes the minimum boundary separation among the three adjacent tooth polygons on each gear that straddle the line of centres. Between samples, every point on gear 1 moves no farther than (R_1\Delta\phi/2) from its nearest sample. Gear 2 rotates at the ratio (z_1/z_2), so its corresponding displacement is bounded by (R_2(z_1/z_2)\Delta\phi/2).

The relative displacement bound is therefore:

[
\delta_{max} = \left(R_1 + \frac{z_1}{z_2}R_2\right)\frac{\Delta\phi}{2}
]

If the sampled minimum boundary gap is (g_s), then:

[
g_{lower}=g_s-\delta_{max}
]

A strictly positive (g_lower) is a conservative separation certificate between every pair of adjacent phase samples for the represented three-tooth local mesh patch, assuming rigid 2-D polygon profiles and the stated motion model. The phase grid is refined by doubling until the lower bound is positive, an actual sampled interference is found, or the configured maximum is reached.

## Case selection

For each WP-72O mesh/target case, WP-72P re-evaluates the same 0.25 µm centre-distance grid and selects the most negative observed safe offset. It regenerates the actual WP-72L backlash-adjusted profiles and applies the phase bound at that centre distance.

## Limits

The local patch is not a complete gear-body model. Teeth outside the three-tooth patch, the gear root/web/body, axial geometry, and interactions outside the represented patch are not certified by WP-72P. The result must not be described as whole-wheel or complete-gear collision proof.

This bound is intentionally conservative. An unresolved lower bound is not proof of collision; it means this certificate did not establish separation at the configured refinement limit. A positive result covers only the represented local 2-D polygon patch and ideal rigid centre-distance motion. It does not cover exact analytic CAD solids, full gear-body interference, axial geometry, arbor/bearing deflection, runout, manufacturing tolerance stacks, lubrication, contact stress, wear, escapement loads, or production acceptance.

No exact CAD dependency is installed or added by this work. No design is frozen, no manufacturing drawing is released, and no supplier or spend action is authorized.
