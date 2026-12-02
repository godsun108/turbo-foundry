# WP-72N — Backlash-Adjusted Centre-Distance Operating Envelope

- **Document ID:** SEB-C01-WP-72N
- **Status:** discrete sampled-2D operating-envelope study
- **Predecessors:** WP-72L actual rack profiles; WP-72M adjusted-profile swept validation
- **Engine:** `tools/c01_wp72n_center_distance_envelope.py`
- **Test:** `tools/test_c01_wp72n_center_distance_envelope.py`
- **Receipt:** `tools/report_c01_wp72n.py`

## Objective

WP-72M showed that the tested backlash targets do not share the same tolerance disposition. WP-72N maps the sampled tooth-body response against centre-distance offsets for each existing mesh identifier and each 1–4 µm reference-pitch backlash target.

## Method

1. Generate and measure the actual WP-72L rack-adjusted profiles.
2. Preserve the per-member cutter-width additions.
3. Sweep those same profiles at centre-distance offsets of −5, −2.5, 0, +2.5, and +5 µm.
4. Record the sampled minimum 2-D polygon boundary gap and any detected interference at each offset.
5. Report only the observed safe grid points; do not interpolate a continuous safe interval.

The screen uses 12 phase samples per offset as an exploratory grid. This is deliberately lower resolution than WP-72M's nominal and convergence screens. Any promising region must return to finer phase convergence and expanded tolerance analysis.

## Interpretation

- Reference-pitch backlash and sampled minimum polygon boundary gap are distinct measurements.
- A positive sampled gap is not a continuous-phase collision proof.
- The five-point offset grid is not a production tolerance stack.
- Duplicate source mesh identifier MESH-10-60-B remains preserved.
- No backlash target, centre distance, or tolerance is selected by this report.

## Release limitations

Continuous centre-distance bounds, continuous phase collision freedom, exact CAD Boolean validation, 3-D solid clearances, contact stress, root strength, materials, lubrication, wear, thermal effects, production process capability, and manufacturing release remain open.
