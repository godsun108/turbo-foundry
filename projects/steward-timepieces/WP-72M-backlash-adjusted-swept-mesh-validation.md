# WP-72M — Backlash-Adjusted Swept-Mesh Validation

- **Document ID:** SEB-C01-WP-72M
- **Status:** provisional sampled-2D validation; engineering disposition emitted by report
- **Predecessors:** WP-72H swept mesh, WP-72L actual rack-cutter backlash profiles
- **Engine:** `tools/c01_wp72m_adjusted_swept_mesh.py`
- **Test:** `tools/test_c01_wp72m_adjusted_swept_mesh.py`
- **Receipt:** `tools/report_c01_wp72m.py`

## Objective

Close the loop between the pair-level backlash allocation, the actual generated rack-modified tooth profiles, and their swept tooth-body interaction. WP-72M does not substitute the unmodified WP-72G profile into the swept engine: it passes each member's WP-72L cutter-width addition into WP-72H, which regenerates the altered profiles and sweeps those polygons.

## Procedure

For each of the four source mesh identifiers, evaluate pair-level reference-pitch backlash targets of 1, 2, 3, and 4 µm. The duplicate MESH-10-60-B source identifier is retained as a duplicate rather than silently redefined.

1. WP-72L allocates the target across both gears and regenerates the rack-cut profiles.
2. WP-72L measures each member's reference-pitch tooth thickness and closes the pair-level reference-pitch backlash budget.
3. The per-member rack-cutter tooth-thickness additions are passed to WP-72H.
4. WP-72H regenerates the adjusted profiles and sweeps the actual resulting polygons through one repeating tooth-mesh cycle.
5. Phase-grid convergence is evaluated at 24, 48, and 96 samples.
6. The 3×3 centre-distance/profile-shift sensitivity matrix is rerun using the same backlash-adjusted member profiles.

## Measurement separation

Two measurements must not be conflated:

- **Reference-pitch circular backlash:** derived from the sum of the measured gear tooth thicknesses at the reference pitch circles.
- **Sampled minimum polygon boundary gap:** the minimum Euclidean separation of the two generated 2-D tooth-body polygon boundaries over the evaluated phase samples.

The latter is not a direct measurement of backlash, a continuous-phase lower bound, or a substitute for analytical involute contact analysis. A collision or unresolved sampled clearance rejects the provisional adjusted-profile gate even when the pair backlash arithmetic closes.

## Acceptance and limitations

The provisional WP-72M gate requires all four source identifiers and all four target values to pass the nominal sampled sweep, empirical phase convergence, and all nine bounded sensitivity cases. No average across failing cases is permitted.

This work does not establish continuous-phase collision freedom, exact CAD Boolean validity, 3-D tooth/shaft/bridge clearance, contact stress, root bending strength, material or heat-treatment suitability, lubrication, wear, thermal behaviour, production tolerance capability, or manufacturability. No backlash target is selected and no manufacturing release is authorized.
