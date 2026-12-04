# WP-76 — P0 Going-Train Candidate Synthesis

**Document ID:** C01-WP-76  
**Revision:** 0.1  
**Status:** Candidate topology study; no architecture selected  
**Predecessors:** WP-09, WP-10, WP-13, WP-20, WP-69, WP-74, WP-75

## 1. Purpose

Compare plausible P0 going-train arrangements and define the evidence required to turn one into a dimensioned train. This package does not select tooth counts, gear modules, materials, barrel or escapement components, arbor coordinates, or a physical package.

## 2. Controlling requirements

- WP-09 establishes a 4 Hz oscillator target (28,800 vph), with balance inertia, hairspring stiffness, escapement type, impulse demand and acceptance limits still open.
- WP-10 establishes the barrel-to-escapement energy path, ideal gear-ratio equations, torque-angle measurement method and common-boundary energy accounting. It explicitly does not select a gear train.
- WP-13 controls integrated energy accounting and concurrent complication-load verification.
- WP-20 controls functional layout; normalized dial zones are not physical coordinates.
- WP-69 is a chronograph counter-train candidate, not the P0 timekeeping train. Its assumed 1 rpm source is not approved P0 input data.
- WP-74 controls P0 interface and geometry-release boundaries.
- WP-75 controls the functional P0 power-path graph.

The 4 Hz oscillator target corresponds to 8 beats per second under the WP-09 convention. It does not determine escape-wheel speed until the escapement architecture and event/advance convention are approved.

The conventional minute indication target is 1 revolution/hour. A conventional fourth-wheel seconds output target is 1 revolution/minute. These are display kinematic anchors, not proof of a dimensioned physical train.

## 3. Candidate topologies

The machine-readable candidate set is stored in the WP-76 data directory.

### Candidate A — Conventional center-minute / fourth-wheel seconds

Barrel output drives the center-wheel arbor; the center wheel carries the minute indication at 1 revolution/hour; a third-wheel stage transmits and increases speed; the fourth wheel provides a 1 revolution/minute seconds output and drives the selected escapement interface.

Evaluate its familiar service architecture, direct seconds output, exact ratio schedule, barrel behavior, escapement compatibility, and package/support requirements.

### Candidate B — Conventional core with relocated seconds take-off

Retain the conventional center-minute and fourth-wheel timekeeping core, but use a separate transfer/idler stage to place the running-seconds arbor at a package-compatible location.

Evaluate the possible dial-side flexibility against added meshes, pivots, losses, backlash, tolerance sensitivity, axial stack and support requirements. No transfer mesh count is assumed.

### Candidate C — Alternative arbor/package topology

Develop a purpose-built placement of center, intermediate and seconds-output arbors while preserving external display cadence and escapement requirements.

Evaluate square-package integration, bridge support, service access, compound-arbor complexity and exact-ratio closure. No C-01 chronograph geometry is inherited.

All three remain unselected. No candidate is scored or ranked because the physical envelope, source component data, escapement choice and verified load data are incomplete.

## 4. Kinematic closure anchors

| Function | Target | Basis |
|---|---:|---|
| Center-minute indication | 1 rev/hour | Conventional minute-hand target |
| Fourth-wheel seconds output | 1 rev/minute | Conventional direct fourth-wheel seconds target |
| Balance oscillator | 4 cycles/second | WP-09 project target |
| Balance beats | 8 beats/second | WP-09 derived convention |
| Escape-wheel speed | TBD | Requires selected escapement event convention |
| Barrel output speed | TBD | Requires controlled barrel data |

For each external mesh, driven speed / driver speed equals driver tooth count / driven tooth count. Ideal torque multiplication is the inverse. An external mesh reverses direction. Compound-train ratios are products of exact rational stage ratios. Record all wheels/pinions rigidly coupled on each arbor.

A future schedule must close barrel to center-minute output, center-minute to seconds output, train to selected escapement, and all approved display/complication take-offs. Do not use floating-point approximations as the sole proof.

## 5. Common comparison criteria

Every candidate must be evaluated against the same criteria: exact kinematic closure and direction; mesh and pivot count; measured barrel-to-escapement energy feasibility; escapement compatibility; tooth geometry and tolerance; radial/axial package fit; bridge and bearing support; display and complication take-offs; assembly, lubrication and serviceability; manufacturability and inspection.

Missing evidence is not_evaluable, not a pass. No weighted score or winner is generated until evidence and weighting approval exist.

## 6. Required inputs

| Input | Source | Disposition |
|---|---|---|
| Barrel torque-angle curve and usable range | WP-08/WP-10 measurement | Missing |
| Barrel output rotation relationship | Controlled barrel data | Missing |
| Center-minute and seconds cadence | C-01 display requirements | Target anchors recorded |
| Escapement type/event convention | WP-09 trade study | Open |
| Escape-wheel tooth count/geometry | Selected escapement design | Open |
| Balance inertia and hairspring stiffness | WP-09 measurement/supplier data | Missing |
| Gear tooth system and manufacturable limits | Controlled design basis | Open |
| XY/Z datums and movement envelope | WP-13/WP-20/WP-74 | Open |
| Bearing/pivot friction and support | Controlled data and tests | Missing |
| Chronograph/calendar incremental loads | WP-11/WP-12/WP-13 tests | Missing |

## 7. Gates

- **G76-A Candidate definition:** paths, assumptions, exclusions and ownership are recorded.
- **G76-B Requirement closure:** display cadence, escapement convention and barrel inputs are established.
- **G76-C Exact kinematic schedule:** integer tooth counts, exact rational ratios, arbor coupling and direction close.
- **G76-D Energy feasibility:** measured torque-angle and load data close at common boundaries across wind states and operating modes.
- **G76-E Packaging comparison:** controlled datums/envelope support radial, axial, tolerance and bearing analyses.
- **G76-F Architecture selection:** documented trade review and human approval.

## 8. Release boundary

No component selection, supplier contact, purchases, external spend, fabrication, manufacturing release, architecture freeze, merge or deployment is authorized.

**Success criterion:** a selected P0 topology supported by exact kinematic closure, measured energy feasibility, controlled package geometry and service/manufacturing review—not a ratio-only result.
