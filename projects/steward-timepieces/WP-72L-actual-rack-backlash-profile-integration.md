# WP-72L — Actual Rack-Cutter Backlash Profile Integration

**Status:** generated 2-D profile screen; no target selected  
**Candidate:** C01-WP72L-ACTUAL-RACK-BACKLASH-PROFILE-001  
**Baseline module:** 0.080 mm  
**Pressure angle:** 20°  
**Profile-shift scope:** zero-sum external gear pairs

## Objective

WP-72K allocated a pair-level reference-pitch backlash target to the two gears. WP-72L applies each member's allocation to the actual WP-72F downward rack cutter and regenerates the WP-72G shifted tooth profile.

This is not an arbitrary polygon translation. The active rack flank boundaries are widened symmetrically by half the member's allocated tooth-thickness addition on each flank. The rack tip land and fillet geometry are reconstructed from the widened cutter outline, then the rack-envelope transformation generates the changed gear profile.

## Geometry implementation

For a member allocation Δs:

- The rack cutter's half-width at both the pitch line and its parallel tip land is increased by Δs/2.
- Both active flank lines move outward by Δs/2.
- The existing cutter tip-fillet radius is retained; tangent points and fillet centres are recomputed from the widened rack outline.
- The altered rack outline is passed through the existing WP-72G shifted envelope, including its positive-shift pinion root treatment.
- The involute reference-phase check accounts for the reduced gear tooth thickness.

The zero-addition path is intended to reproduce the existing WP-72G profile exactly.

## Independent reference-pitch measurement

The generated closed tooth polygon is intersected with its own reference pitch circle using analytic segment-circle intersection calculations. The two flank intersection angles are used to measure angular tooth thickness; multiplying by the reference pitch radius gives circular tooth thickness.

The expected member tooth thickness is:

s = m(π/2 + 2x tan α) − Δs.

The measured pair-level reference-pitch backlash is:

j = πm − (s₁,measured + s₂,measured).

WP-72L reports each member's tooth-thickness residual and the pair-level backlash residual. This checks the geometry that was actually generated, rather than merely repeating the WP-72K allocation arithmetic.

## Test matrix

The executable report evaluates the four existing mesh identifiers at 1, 2, 3, and 4 µm pair-level reference-pitch targets, with a symmetric 50/50 allocation. The duplicate MESH-10-60-B identifier is retained as it exists upstream; it is not silently changed into another train.

Tests also cover zero-addition profile identity, actual profile change under cutter widening, four distinct gear-member geometries, pair-level closure, and asymmetric allocation.

## Engineering boundaries and next gate

A WP-72L profile pass means only that the sampled 2-D rack-generated tooth is closed, passes the current WP-72G shifted-profile checks, and measures to the specified reference-pitch tooth thickness within the declared numerical tolerance.

It does not prove continuous-phase tooth-body clearance, 3-D swept-solid validity, contact stress, root bending strength, lubrication, elastic deflection, temperature behaviour, production tolerances, or manufacturing readiness.

WP-72M must pass the altered profiles into the WP-72H swept-mesh engine, including phase convergence and centre-distance/tolerance sweeps. Sampled polygonal gap and analytical transverse backlash must remain separate reported quantities.
