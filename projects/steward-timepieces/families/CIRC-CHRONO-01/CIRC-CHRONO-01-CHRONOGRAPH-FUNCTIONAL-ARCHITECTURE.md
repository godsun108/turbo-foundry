# CIRC-CHRONO-01 Chronograph Functional Architecture

- **Document ID:** CIRC-CFA-001
- **Revision:** 0.1
- **Status:** Independent functional discovery baseline; requirements not yet approved
- **Family:** CIRC-CHRONO-01 circular mechanical chronograph
- **Authority:** CIRC-CHRONO-01 family brief, FAC-001, STEWARD Horological Magna Carta

## 1. Purpose and independence

Establish a clean functional discovery framework for the circular chronograph. This document intentionally does not inherit C-01's movement, dimensions, winding system, calendar, module allocation, display layout, totalizer range, or physical architecture.

The circular family is not required to duplicate C-01's central chronograph seconds, separate running seconds, 30-minute counter, or 12-hour counter. Those are C-01 requirements only unless independently justified and approved for this family.

## 2. Requirements discovery

The following questions remain open and must be resolved at the family requirements gate:

| ID | Decision to establish | Current status |
|---|---|---|
| CIRC-CHR-F-001 | Primary purpose: timing instrument, everyday chronograph, or another identity | OPEN |
| CIRC-CHR-F-002 | Required elapsed-time resolution and maximum interval | OPEN |
| CIRC-CHR-F-003 | Chronograph seconds indication: central, subdial, digital-like mechanical aperture, or other | OPEN |
| CIRC-CHR-F-004 | Minute totalizer required? Range and graduation? | OPEN |
| CIRC-CHR-F-005 | Hour totalizer required? Range and graduation? | OPEN |
| CIRC-CHR-F-006 | Running-seconds indication required? | OPEN |
| CIRC-CHR-F-007 | Split/lap/flyback or other advanced timing functions required? | OPEN |
| CIRC-CHR-F-008 | Start/stop/reset control count, placement and command feel | OPEN |
| CIRC-CHR-F-009 | Winding and power strategy | OPEN |
| CIRC-CHR-F-010 | Accuracy, reserve, shock, water resistance and service targets | OPEN |

No range, resolution, counter count, or complication is presumed.

## 3. Provisional state vocabulary

The following generic states are a vocabulary for requirements capture, not an approved behavior specification:

- **ZERO / RESET:** timing function inactive and indications at defined origin.
- **RUNNING:** elapsed-time measurement active.
- **STOPPED / HELD:** measurement paused with accumulated value retained.
- **RESETTING:** transient return-to-origin operation.
- **SPLIT / LAPPED:** optional state only if a split-time function is required.
- **FLYBACK TRANSIENT:** optional direct reset-and-restart behavior only if flyback is required.

A transition table must be authored after the functional requirements gate establishes which states and commands exist. No assumption is made that the circular family needs all C-01 states or functions.

## 4. Candidate functional energy path

A generic candidate path for investigation is:

**Energy source → timekeeping train → chronograph power take-off → controllable engagement → elapsed-time counting and indication → optional higher-order totalization.**

This is a functional placeholder only. The energy source may be manually wound, automatically wound, or another mechanically justified arrangement. The chronograph may be integrated, modular, or use another architecture. None is selected.

The study must separately account for:
- base timekeeping demand;
- incremental chronograph running demand;
- switching transients;
- reset or flyback transient demand, if applicable;
- impact on amplitude, rate and usable power reserve;
- friction, lubrication, wear and service burden.

No numerical energy or performance targets are assigned before the requirements review and measurement plan.

## 5. Failure-mode discovery checklist

| Failure class | Potential effect | Required future verification |
|---|---|---|
| Engagement failure | Timing does not start or starts intermittently | Start reliability under defined torque states |
| Disengagement failure | Timing continues after stop command | Stop-hold and residual-motion test |
| Accumulation error | Elapsed value drifts or skips | Calibrated interval comparison |
| Counter carry/indexing failure | Higher-order totalizer misses or duplicates counts | Boundary and repeated-cycle test |
| Reset failure | Indications do not return to origin | Zero-return repeatability |
| Control conflict | Invalid simultaneous or repeated commands | Command-state and misuse test |
| Excess load | Timekeeping performance degrades during timing | Matched chronograph OFF/ON measurement |
| Shock sensitivity | State changes or loss of indication under shock | Defined shock test after requirements approval |
| Wear / contamination | Increasing friction or unreliable operation | Endurance and service inspection |

Applicability and severity cannot be ranked until the functions and architecture are selected.

## 6. Requirements gate and next actions

Before any detailed mechanism design:
1. Approve the watch's chronograph identity and intended user tasks.
2. Set resolution, interval range, and required indications.
3. Decide whether split, flyback, or other advanced functions are in scope.
4. Define command behavior and invalid-command response.
5. Establish winding/power strategy independently.
6. Set measurable performance and durability targets.
7. Create the state-transition table and functional verification plan.
8. Compare integrated, modular and purpose-built concepts only after requirements are stable.

## 7. Explicit non-inheritance statement

No C-01 component, module, geometry, ratio, winding arrangement, calendar mechanism, display arrangement, or performance target is inherited by CIRC-CHRONO-01 through this document. A future common functional contract may be considered only after both families' approved requirements are compared.

## 8. Revision history

| Revision | Change |
|---|---|
| 0.1 | Initial independent requirements-discovery, state vocabulary, energy-path and failure-mode framework |
