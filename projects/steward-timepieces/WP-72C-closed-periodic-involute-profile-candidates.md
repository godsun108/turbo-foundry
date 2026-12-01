# WP-72C — Closed Periodic Involute Profile Candidates

**Status:** computational 2-D candidate generation implemented; automated CI pending.  
**Scope:** close WP-71 analytical involute flanks into periodic gear-perimeter polygons for the four declared C-01 meshes.  
**Not a release:** no rack-generated trochoidal roots, solid model, swept cutter simulation, phase-resolved tooth-body collision proof, strength validation, or manufacturing approval.

## Implementation

- `tools/c01_wp72c_closed_profile.py` generates one complete sampled perimeter per gear.
- Two involute flanks are assembled per tooth from base circle to addendum circle.
- Addendum lands and root lands are sampled circular arcs.
- Root closure uses radial connectors from the base circle to the root circle. These are deliberately identified as a geometric placeholder, not a rack-generated trochoidal root.
- Profiles are returned in gear-fixed XY millimetres with an implicit final-to-first closing segment, vertex count, signed area, radial bounds, and explicit release flags.
- Mesh candidate generation covers both members of all four WP-69 physical mesh instances.

## Current C-01 mesh coverage

| Mesh | Teeth | Nominal center distance |
|---|---:|---:|
| MESH-10-60-A | 10 / 60 | 2.800 mm |
| MESH-12-60 | 12 / 60 | 2.880 mm |
| MESH-10-40 | 10 / 40 | 2.000 mm |
| MESH-10-60-B | 10 / 60 | 2.800 mm |

The listed distances are inherited design inputs, not evidence that these candidate profiles have acceptable backlash or clearance.

## Mathematical construction

For each gear, the involute parameter is sampled from the base circle to the addendum circle:
`r(t)=r_b\sqrt{1+t^2}`, with involute angular advance `inv(t)=t-atan(t)`.

The half-tooth angular envelope is constructed from the pitch half-thickness plus the pressure-angle involute correction. The two flanks are mirrored about the tooth centerline. A circular addendum arc joins their tips; radial root connectors and a circular root land close each tooth-space interval.

## Verification boundary

The new unit tests cover finite coordinates, positive signed area, root/addendum radial bounds, parameter rejection, and generation of both members of all four mesh instances. CI is the next gate.

A passing unit suite would prove the code's declared 2-D construction and regression behavior only. It would **not** prove:
- the WP-72B rack-envelope derivation matches a real hob/shaper cutter convention;
- the radial root connector is free of undercut or stress concentration;
- mating gears clear over a complete rotation at minimum/nominal/maximum center distance;
- backlash, contact ratio, or tooth strength are acceptable;
- the gear train is suitable for manufacture.

## Next gate — WP-72D

1. Independently compare the involute flank coordinates against a second implementation or CAD reference.
2. Generate rack-generated root trochoids from a validated cutter definition.
3. Add robust 2-D polygon self-intersection and inter-gear clearance checks across a full relative phase sweep, including tolerance extremes.
4. Add a clear acceptance/rejection report per physical mesh.
5. Only after these checks, evaluate profile-shift allocations and select provisional geometry.
