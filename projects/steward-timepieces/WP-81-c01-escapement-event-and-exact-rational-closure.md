# STEWARD C-01 — WP-81 Escapement Event and Exact-Rational Kinematic Closure

**Document ID:** C01-WP-81  
**Revision:** 0.1  
**Status:** Analytical method and software regression contract; no escapement or tooth schedule selected  
**Predecessors:** WP-09, WP-10, WP-25, WP-75, WP-76, WP-80, WP-SQ-08, WP-SQ-09, WP-SQ-10  
**Implementation authority:** `tools/c01_going_train.py` (WP-25 exact-rational path model)

## 1. Purpose

Consolidate the existing C-01 oscillator convention, escapement event definitions, and exact-rational going-train model into one controlled calculation contract. WP-81 is an integration and verification package; it does not create a second train solver and does not supersede WP-25 or WP-SQ-08.

The immediate correction is semantic: a balance **beat**, an escapement **wheel-advancement event**, a locking/release action, and a tooth advance are related only when the selected mechanism's kinematics establish that relationship. They are not interchangeable terms.

## 2. Controlled oscillator convention

WP-09 defines a complete balance cycle as a full return to the same phase and direction. A beat is one half-oscillation.

At the 4 Hz project target:

| Quantity | Exact value | Status |
|---|---:|---|
| Complete balance cycles | 4 s⁻¹ | Project target |
| Beats per complete cycle | 2 | WP-09 convention |
| Beat frequency | 8 s⁻¹ | Derived target |
| Full-cycle period | 1/4 s = 0.250 s | Derived target |
| Beat interval | 1/8 s = 0.125 s | Derived target |

These are kinematic conversions, not measured oscillator behavior or a timekeeping-performance claim.

## 3. General wheel-advancement relationship

For each independently rotating wheel, define:

- (f): complete balance cycles per second;
- (b): wheel-advancement events per complete balance cycle;
- (L): corresponding wheel-advancement events per wheel revolution.

Then the ideal wheel speed is:

[
n_{wheel}=60\frac{f b}{L}\quad\mathrm{rpm}
]

The software accepts (f), (b), and (L) as explicit rational inputs and returns an exact rational RPM. It does not infer (b) or (L) from a family name, tooth count, or the 4 Hz target.

For a one-tooth-per-event wheel, (L=N), where (N) is the actual tooth count. Only in that explicitly defined case:

[
n_{wheel}=60\frac{f b}{N}
]

For the conventional Swiss-lever comparison convention—two advancement events per full cycle, one tooth advanced per event—(b=2), (L=N), and at 4 Hz:

[
n_{escape}=\frac{480}{N}\quad\mathrm{rpm}
]

This is a conditional reference relationship, not an approved C-01 architecture or tooth count. The actual value of (N) remains TBD.

## 4. Event semantics and multi-wheel architectures

An event ledger must distinguish at least:

- unlock initiation;
- release;
- wheel advancement;
- impulse transfer;
- impulse termination / drop;
- re-lock;
- safety and banking actions.

Only the explicitly identified **wheel-advancement event** is counted in (b) and (L) for the speed equation. A lock or impulse action is not automatically another advancement event.

For a multi-wheel escapement, calculate each wheel independently. Each wheel receives its own component identity, (b), (L), speed, direction, and coupling relationship. Do not collapse coaxial or compound wheels into one equivalent wheel unless the model preserves their individual angular relationships.

## 5. Relationship to WP-25 and prior square studies

- WP-09 controls the oscillator target and beat convention.
- WP-SQ-08 documents the symbolic event relationship and conventional lever sensitivity case.
- WP-SQ-09 and WP-SQ-10 define architecture comparison and event-map evidence needs.
- WP-25 remains the sole exact-rational shaft/gear path solver and conditional escapement calculation authority.
- WP-75 remains the functional power-path graph.
- WP-76 retains the three unselected P0 train topology candidates.
- WP-80 retains the open escapement family comparison.

WP-25's existing `compare_escapement_frequency` helper is retained for compatibility with its explicit beats-per-cycle / events-per-wheel-revolution input convention. WP-81 adds a more directly named general wheel-advancement helper; it does not silently reinterpret or remove the existing API.

## 6. Conditional interface to the seconds arbor

The fourth arbor's 1 rpm running-seconds role remains a conditional functional hypothesis, not approved physical architecture.

If—and only if—the fourth arbor is approved at 1 rpm and directly drives a single escape-wheel pinion through one mesh, then the required ideal speed-ratio magnitude is numerically equal to the escape-wheel RPM in rpm. For the conventional lever comparison case this would be (480/N). No wheel/pinion teeth, mesh, direction, module, center distance, or geometry is assigned here.

If the topology includes an idler, compound arbor, coaxial wheel, or alternate take-off, represent the actual graph in WP-25 and evaluate its unique path. The solver must continue to report no-path and multiple-path conditions rather than choosing arbitrarily.

## 7. Verification contract

The WP-25 helper and WP-81 general helper must satisfy:

1. 4 Hz × 2 beats/cycle = exactly 8 beats/s.
2. Full-cycle and beat intervals are exactly 1/4 s and 1/8 s.
3. A conventional one-tooth-per-event comparison with (b=2) and (L=N) returns exactly (480/N) rpm.
4. A general explicitly supplied (b) and (L) returns exactly (60fb/L) rpm, without floating-point approximation.
5. Zero, negative, fractional-count, boolean, missing, or non-finite event inputs are rejected.
6. Tooth count is not treated as an event convention unless one-tooth-per-event is explicitly stated.
7. Multi-wheel event conventions remain separate per wheel.
8. WP-25 exact-rational train paths preserve signed direction and reject ambiguous paths.
9. No numeric C-01 escape speed or final-stage ratio is released while (N), (b), (L), and the physical interface remain unapproved.

Synthetic test values are software fixtures only and are never promoted into C-01 design inputs.

## 8. Open evidence and next gate

Still required before numerical final-stage closure:

- approved escapement architecture and exact reference implementation;
- event ledger for both half-cycles and every moving wheel;
- approved (b) and (L) for each wheel;
- actual escape-wheel tooth count and tooth-advance convention;
- approved fourth-arbor function and final-stage topology;
- measured or controlled barrel speed and torque behavior;
- approved gear system, arbor coordinates, support, clearances and tolerance inputs.

Passing the software tests establishes arithmetic and schema behavior only. It does not validate contact geometry, locking, impulse, shock safety, torque, energy, amplitude, rate, manufacturability, or physical fit.

## 9. Disposition and release boundary

WP-81 closes the calculation vocabulary and exact-arithmetic regression contract. It does **not** select Swiss lever, Co-Axial, detent, a tooth count, a wheel speed, a gear ratio, or a physical layout.

C-01 remains chronograph + weekday + date only. Month indication remains outside C-01. No CAD geometry release, procurement, fabrication, assembly, design freeze, merge, or deployment is authorized.

**Success criterion:** every future escape-wheel speed is traceable to an explicitly defined wheel-advancement event model and an exact-rational WP-25 train path, with all unapproved inputs left unresolved.
