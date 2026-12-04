# WP-72B — Rack Rolling-Envelope Profile Generation

**Status:** analytical 2-D envelope traces generated; not closed tooth solids or collision release.  
**Parent:** C-01 / WP-72.

## Method

The generator applies rack/gear rigid rolling kinematics. With rack pitch line y=0, gear center at (0,-r), rack translation x=-rθ, and rack-edge tangent (tx,ty), the envelope condition yields:

\[
\theta = \frac{x+y(t_y/t_x)}{r}
\]

Each sampled cutter-boundary point is transformed into the gear-fixed frame by:

\[
p_g = R(-\theta)\begin{bmatrix}x-r\theta\\y+r\end{bmatrix}
\]

The code records source edge, edge parameter, generating rotation, transformed coordinates, and the residual of the envelope condition. Vertical rack edges are singular in this parameterization and fail closed rather than being silently approximated.

## Coverage

WP-72B generates a separate trace for each member of all four physical mesh instances: 10:60 A, 12:60, 10:40, and 10:60 B. The profile shift is deliberately set to zero in this raw generating trace so that the generated base geometry is not confused with an optimized candidate. Profile-shifted cutter offsets and mating-pair closure are a subsequent controlled step.

## Limitations and remaining validation

These are sampled 2-D cutter-envelope traces. They are not yet assembled into closed gear tooth spaces/solids. The declared rack cutter polygon/tool convention needs independent verification against a recognized gear-generation reference or CAD implementation. No Boolean intersection, tooth-body phase sweep, root/tip clearance, backlash closure, contact stress, strength, efficiency, or manufacturing qualification is claimed.

Before a full interference result can be issued:
1. Independently cross-check the generated flank and root curves against a second implementation or CAD.
2. Assemble closed, periodic gear profiles with correct tooth-space complement, addendum/root boundaries, and profile-shift transformations.
3. Perform phase-resolved solid intersection/clearance for all four pairs at min/nominal/max center distances.
4. Feed measured/controlled tooth-thickness, runout, pitch and center-distance tolerances into the backlash and clearance stack.
5. Preserve failing cases and worst clearances in machine-readable evidence; do not select a geometry until every gate passes.

## Decision

The rolling-envelope transform is implemented and regression-tested as a sampled trace generator. Full-cycle tooth-body interference remains explicitly **not verified**. No gear geometry is selected or released.
