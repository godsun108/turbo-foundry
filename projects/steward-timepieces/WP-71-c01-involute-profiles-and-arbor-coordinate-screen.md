# WP-71 — C-01 Involute Profile and Arbor Coordinate Screen

- **Document ID:** SEB-C01-WP-71
- **Revision:** A — initial analytical implementation
- **Status:** Provisional analytical screen; no gear pair, module, profile shift, or layout selected
- **Predecessors:** WP-69 kinematic train; WP-70 dimensional screening
- **Executable model:** `tools/c01_wp71_geometry.py`
- **Tests:** `tools/test_c01_wp71_geometry.py`
- **Machine-readable candidate:** `data/c01-wp71-geometry-candidate-001.json`

## 1. Purpose

Advance the C-01 chronograph train from tooth-ratio and first-dimensional screening into explicit involute flank coordinates, tip-thickness reporting, mesh-path screening, and a candidate arbor-coordinate graph.

This package deliberately separates a mathematical involute flank from a complete generated gear tooth. The supplied flank points run from base circle to addendum circle. Root fillet, opposite flank closure, rack-envelope generation, cutter-tip geometry, and manufacturing tolerances are not inferred.

## 2. Inputs retained from WP-70

The first pass retains the WP-70 sensitivity assumptions solely for comparability:

| Input | Value | Status |
|---|---:|---|
| Module | 0.080 mm | Provisional |
| Reference pressure angle | 20° | Provisional |
| Addendum coefficient | 1.00 | Provisional |
| Dedendum coefficient | 1.25 | Provisional |
| Pinion shift | +0.45 | Candidate |
| Mating-wheel shift | −0.45 | Candidate |

No assumption above is a C-01 requirement or manufacturing specification.

## 3. Geometry generated

The executable model calculates pitch, base, addendum and root radii; estimates tooth-tip thickness from the shifted involute angular thickness; and emits sampled XY coordinates for one involute flank per gear.

The four physical mesh instances represented by WP-69 are:
- 10:60 from the central chronograph-seconds arbor to the minute-intermediate arbor;
- 12:60 from the minute-intermediate arbor to the minute-register arbor;
- 10:40 from the minute-register arbor to the hour-intermediate arbor;
- 10:60 from the hour-intermediate arbor to the hour-register arbor.

There are three unique tooth-count pairs, with the 10:60 pair appearing twice.

## 4. Mesh screening and limitations

The tool calculates working pressure angle, approach/recess path segments, total path of contact, and transverse contact ratio. A positive result is an analytical screen only.

**Rack-generation and cutter interference are not yet simulated.** The tool explicitly reports this limitation. A zero-shift minimum-tooth estimate is not proof that a shifted pinion is free from undercut. A true next-stage validation must specify the generating rack/cutter geometry, cutter tip radius, pressure angle, addendum and dedendum, profile shift, and generating motion; then inspect the generated root, flank, tip thickness, and mating contact over the full mesh cycle.

Root fillet geometry is undefined. The profile data must not be treated as a complete closed tooth polygon or directly released for cutting.

## 5. Candidate arbor coordinates

The JSON records a local XY graph that closes the four WP-69 center distances:
- source to minute intermediate: 2.800 mm;
- minute intermediate to minute register: 2.880 mm;
- minute register to hour intermediate: 2.000 mm;
- hour intermediate to hour register: 2.800 mm.

The origin and orientation are arbitrary. These are candidate center coordinates for the kinematic train graph, not coordinates fitted to the square movement plate. The current chain layout has not been checked for non-meshing wheel-envelope collisions, calendar/going-train interference, plate edge clearance, jewel/pivot dimensions, axial stack, bridge access, or serviceability.

## 6. Verification

The unit tests cover:
- all three unique WP-70 mesh pairs having positive calculated contact ratio;
- involute flank endpoints lying on the specified base and addendum circles;
- positive reported tip thickness for the current sensitivity candidate;
- profile-shift sensitivity;
- all four arbor center distances closing against their coordinates;
- rejection of invalid tooth counts, missing provenance, and incompatible modules.

Passing these tests verifies software behavior for the stated analytical model. It does not validate a manufactured gear or physical movement.

## 7. Open engineering gates

1. Specify the generating rack/cutter and calculate true generated tooth profiles, undercut, root fillet and tip thickness.
2. Run full-cycle mating contact/interference analysis, including tolerance and backlash ranges.
3. Reconsider module and shift allocation against strength, friction, wear, efficiency, and available envelope.
4. Place all chronograph and calendar components in a common 2-D plate layout and identify non-meshing collisions.
5. Define axial levels, arbor diameters, pivots, jewels, endshake, bridges and service access.
6. Verify source speed, counter mode, clutch topology, reset loads, and chronograph torque budget against measured or approved inputs.

## 8. Decision

WP-71 creates explicit involute flank samples and a dimensionally closed candidate arbor graph. It does **not** select geometry or claim rack-generation, interference, package-fit, strength, or manufacturing acceptance. All release flags remain false.
