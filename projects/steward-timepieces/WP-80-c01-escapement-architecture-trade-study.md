# STEWARD C-01 — WP-80 Escapement Architecture Trade Study

**Document ID:** C01-WP-80  
**Revision:** 0.1  
**Status:** Open comparative study; no escapement selected  
**Program:** STEWARD C-01 P0 movement core  
**Predecessors:** WP-09 balance and escapement; WP-10 gear train and energy transmission; WP-27 barrel energy; WP-28 escapement power matching; WP-66 instrumented test-system definition  
**Next gate:** source-backed architecture comparison and controlled interface requirements

## 1. Purpose

WP-80 converts the open escapement-architecture decision in WP-09 into a controlled comparison. It defines candidate families, evidence requirements, wristwatch-specific constraints, and selection gates.

This study does not select an escapement, balance, hairspring, escape-wheel tooth count, impulse convention, geometry, material, lubricant, or supplier. No candidate receives a score or ranking in this revision.

## 2. C-01 design boundary

The escapement is part of the P0 timekeeping core and must ultimately operate with:
- the approved C-01 mainspring/barrel and going train;
- the 4 Hz project oscillator target (28,800 vph), which remains a target rather than a measured result;
- the complete automatic winding system;
- the chronograph load in stopped, running, start, stop, and reset states;
- the weekday/date-only calendar branch;
- the intended wristwatch shock, orientation, temperature, service, and wear environment.

The month indication is excluded from C-01. No LUNAR, C-01M, or P5 ordinal-calendar mechanism is part of this escapement decision.

## 3. Candidate families retained for comparison

### E80-A — Swiss lever escapement

A mature, widely used wristwatch escapement family and the reference candidate for comparison. The study must evaluate its actual pallet/escape-wheel geometry, sliding and impact losses, lubrication stability, shock safety, adjustment sensitivity, parts availability, and service burden for the proposed C-01 scale and duty cycle.

Its familiarity is not automatic proof of lowest energy demand, best rate stability, or best manufacturability for this movement.

### E80-B — Co-axial-family escapement

A distinct candidate family to investigate for its alternative impulse and contact arrangement. The study must use a specific, technically documented implementation rather than treating all variants as interchangeable. Evaluate contact conditions, lubrication requirements, impulse transfer, manufacturing precision, shock behavior, parts availability, and service competence.

No claim of friction elimination, efficiency superiority, or maintenance-free operation is accepted without comparable measured evidence.

### E80-C — Detent / chronometer-type escapement

Retained as a research comparator because of its historical precision-watch role and different release/impulse behavior. Wristwatch suitability must be examined explicitly, particularly shock-induced unlocking risk, safety arrangements, orientation sensitivity, and robustness during normal wear.

This candidate is not presumed suitable for C-01 simply because it is historically associated with precision timekeeping.

### E80-D — Other architecture (evidence-gated)

A future architecture may be introduced only with a defined mechanism description, credible technical references, identifiable implementation, and a clear reason it merits comparison. Novelty alone is not a selection criterion.

## 4. Common comparison criteria

Each candidate must be assessed using the same criteria. Record evidence and uncertainty; use **not_evaluable** where evidence is missing.

| Criterion | Required evidence |
|---|---|
| Kinematic compatibility | Explicit event/advance convention consistent with 4 Hz oscillator target; escape-wheel speed derivation |
| Energy demand | Measured or validated impulse and loss data at a declared interface |
| Amplitude stability | Measured amplitude across reserve states, orientations, temperature, and chronograph states |
| Rate behavior | Measured rate, beat error, positional spread, and repeatability |
| Shock safety | Defined wristwatch shock protocol; unlocking, staff, jewel, and recovery results |
| Contact and lubrication | Contact geometry, friction regime, lubricant locations, aging and contamination behavior |
| Manufacturing | Required geometry, tolerances, finishing, inspection, yield and process capability |
| Serviceability | Adjustment, lubrication, repair, replacement, parts and technician requirements |
| Supply resilience | Identified source or credible in-house process; lifecycle and second-source assessment |
| Integration | Plate/bridge envelope, arbor/support interfaces, axial stack, setting/regulation access |
| Chronograph interaction | Matched chronograph stopped/running trials and transient start/stop/reset effects |
| Lifecycle reliability | Wear, shock, temperature, lubricant aging and repeatability evidence |

Do not combine unlike test boundaries or operating conditions. Do not convert qualitative descriptions into numeric scores without an approved scoring rubric and evidence weighting.

## 5. Required kinematic closure

The 4 Hz target establishes an ideal oscillator period of 0.25 seconds and a beat interval of 0.125 seconds under the existing WP-09 convention. It does not by itself establish escape-wheel speed.

For each candidate, the technical record must define:
1. what constitutes one oscillator cycle and one beat under the selected convention;
2. the number of release/locking/impulse events per cycle;
3. how many escape-wheel teeth advance per defined event;
4. escape-wheel tooth count and resulting wheel speed;
5. the exact rational ratio from the approved seconds-output arbor to the escape wheel;
6. direction of rotation and all compound-arbor relationships.

No assumption of one escape-wheel tooth per beat is permitted unless the chosen architecture and event convention explicitly support it.

## 6. Energy and timing evidence

The comparison must follow the common measurement boundaries and methods in WP-10, WP-27, WP-28, and WP-66.

Required evidence includes:
- escape-wheel or escapement input torque/speed where a defensible measurement plane exists;
- impulse energy and loss accounting with event definitions;
- balance amplitude, rate, and beat error at full, intermediate, and low reserve states;
- chronograph stopped/running comparisons under matched conditions;
- calendar daily-advance event behavior;
- orientation, temperature, lubrication condition, and test duration;
- sensor calibration, uncertainty, repeatability, and fixture parasitic-loss assessment.

An ideal power margin does not prove correct locking, release, impulse waveform, safety action, or stable amplitude. Amplitude must be measured and cannot be inferred from torque or power.

## 7. Mechanical integration evidence

Before architecture selection, each surviving candidate must have a controlled interface definition covering:
- escape-wheel arbor and pivot/jewel support;
- pallet staff, fork, banking, guard and safety interfaces as applicable;
- balance staff, roller, impulse jewel and shock-protection interfaces;
- bridge/mainplate support and adjustment access;
- axial stack, endshake/side-shake and clearance;
- assembly, lubrication, inspection and service access.

All dimensions remain TBD until source-backed and approved. No physical coordinates, gear module, tooth count, pivot diameter, jewel size, pallet angle, banking geometry, or tolerance is created by this study.

## 8. Selection gates

- **G80-A Candidate definition:** each candidate has a specific mechanism description and source provenance.
- **G80-B Kinematic convention:** cycle, beat, release and wheel-advance convention are explicitly closed.
- **G80-C Energy evidence:** comparable measured or validated energy data exist at named boundaries.
- **G80-D Timekeeping evidence:** amplitude, rate and beat-error behavior are measured over the required operating envelope.
- **G80-E Wristwatch robustness:** shock, orientation, temperature, wear and service evidence are adequate.
- **G80-F Integration feasibility:** controlled interfaces and packaging evidence are available.
- **G80-G Design-authority review:** tradeoffs, uncertainty, service strategy and lifecycle risks are presented for explicit human selection.

A candidate may be eliminated only with a documented rationale and evidence. No weighted winner is generated while required evidence is missing.

## 9. Current disposition

All candidate families remain open. No escapement is selected. The 4 Hz frequency remains a project target. The escape-wheel speed, tooth count, impulse convention, balance inertia, hairspring stiffness, geometry, materials, lubrication, shock rating, and manufacturing route remain unresolved.

WP-80 authorizes analytical comparison only. It does not authorize physical testing, procurement, fabrication, CAD geometry release, movement assembly, merge, or deployment.

**Next action:** establish a source-backed technical comparison for E80-A through E80-C, then define the minimum instrumented prototype interfaces needed to discriminate them without prematurely freezing the C-01 plate or bridge geometry.
