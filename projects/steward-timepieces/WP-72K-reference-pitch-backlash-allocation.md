# WP-72K — Reference-Pitch Backlash Allocation

**Status:** analytical allocation basis only; no backlash target selected  
**Candidate:** C01-WP72K-REFERENCE-PITCH-BACKLASH-ALLOCATION-001  
**Module under study:** 0.080 mm  
**Pressure angle baseline:** 20°  
**Profile-shift scope:** zero-sum external gear pairs

## Purpose

WP-72J established the ideal involute working-pressure-angle relationship. At the reference centre distance, a zero-sum profile-shift pair has zero theoretical reference-pitch circular backlash. WP-72K converts a pair-level reference-pitch backlash target into explicit rack-cutter tooth-thickness additions for each gear member.

This is the geometric allocation needed before changing the WP-72G rack-generated tooth profiles. It is not yet a regenerated tooth profile.

## Allocation

For a gear with module m, tooth count z, profile shift x, and reference pressure angle alpha, the unmodified reference-pitch circular tooth thickness is:

s = m * (pi/2 + 2*x*tan(alpha)).

Let the desired pair-level reference-pitch circular backlash be j_t. Allocate it between the two members with nonnegative fractions w1,w2, where w1+w2=1.

Delta_s_i = w_i * j_t.

Each rack cutter tooth is widened by Delta_s_i, so the generated gear tooth is thinned by the same amount. Because the rack cutter has two flanks, each flank moves outward by:

delta_i = Delta_s_i / 2.

The resulting reference-pitch gear tooth thickness is:

s_i' = s_i - Delta_s_i.

For a zero-sum profile-shift pair at reference centre distance, the reference circular pitch is p=pi*m, and the pair closes when:

j_t = p - (s_1' + s_2').

The default allocation is symmetric (50/50), but the calculator supports a different split when a future engineering justification exists.

## Worked dimensional implications

For a 2 µm pair-level target with symmetric allocation:

- Each gear tooth is reduced by 1 µm at its reference pitch circle.
- Each rack cutter tooth is widened by 1 µm.
- Each of that cutter tooth's two flanks moves outward by 0.5 µm.

For a 4 µm pair-level target, the corresponding values are 2 µm per member and 1 µm per cutter flank.

These are geometric dimensions, not manufacturing tolerances. No target has been selected.

## Candidate coverage

The report carries forward the exact four WP-72G/WP-72H identifiers. MESH-10-60-B is currently a duplicate 10:60 case in the upstream candidate source; it is retained as-is and explicitly not reinterpreted as a different train.

## Required next gate: apply the offset to the real rack geometry

WP-72L must:

1. Extend the downward rack cutter construction so its active flank lines and tangent fillets are generated from the widened cutter tooth, not merely annotate an offset.
2. Carry the new cutter geometry through the WP-72G envelope transformation.
3. Recalculate the involute base-flank phase / tooth-thickness relation and verify reference-pitch thickness from the generated profile.
4. Recheck rack-fillet joins, tooth-tip land, root closure, simple-polygon integrity, undercut and pinion geometry.
5. Run WP-72H sampled swept-mesh checks over the altered profiles and center-distance sensitivity.
6. Compare the polygonal result with the WP-72J analytical reference-pitch budget and explain any numerical discretization residual.

## Engineering boundaries

The present executable module only closes the pair-level reference-pitch thickness budget and returns the cutter flank offsets. It does not edit WP-72F or WP-72G, generate new polygons, select a backlash target, prove contact ratio or strength, or establish manufacturing readiness.

Exact CAD solid validation remains unavailable unless a suitable CAD kernel is present on the controlled runner. The WP-72I rational predicates remain exact only for the polygon vertices supplied to them. WP-72H remains a sampled 2-D screen, not a continuous-phase or 3-D proof.
