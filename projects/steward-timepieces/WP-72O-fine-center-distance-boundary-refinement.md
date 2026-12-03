# WP-72O — Fine-Grid Centre-Distance Boundary Refinement

- **Document ID:** SEB-C01-WP-72O
- **Status:** fine discrete 2D swept-screen refinement
- **Predecessors:** WP-72L, WP-72M, WP-72N

## Purpose

WP-72N identified coarse sampled safe/unsafe transitions. WP-72O refines those regions with 17 centre-distance samples per mesh/target case and 24 phase samples per centre-distance point.

## Refinement windows

- 1 µm backlash: −3 to +1 µm centre-distance offset
- 2 and 3 µm backlash: −5.5 to −1.5 µm
- 4 µm backlash: −8 to −4 µm

Each window uses 0.25 µm increments. These are exploratory windows around the transitions observed in WP-72N, not assumed production tolerances.

## Method and reporting

WP-72O regenerates the actual WP-72L backlash-adjusted rack profiles through WP-72N and evaluates the WP-72H sampled swept polygon screen. It reports the highest observed interfering offset and lowest observed safe offset as an adjacent sampled bracket only when the grid establishes one.

No interpolation is used to claim a continuous limit. The phase count is increased from WP-72N's 12 to 24 but remains a finite sample.

## Limitations

This is not continuous-phase proof, exact CAD Boolean analysis, 3D contact analysis, a production tolerance stack, or a manufacturing release. The CAD kernel inventory found no available exact solid-model kernel on the current runner; no dependency was installed.
