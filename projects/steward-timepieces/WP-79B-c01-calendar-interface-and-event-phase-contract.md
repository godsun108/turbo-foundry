# WP-79B — C-01 Calendar Interface and Event-Phase Contract

**Document ID:** C01-WP-79B  
**Revision:** 0.1  
**Status:** Preliminary requirement-level interface contract; physical architecture open  
**Program:** STEWARD C-01  
**Scope authority:** WP-78; weekday/date only  
**Inputs:** WP-79 Rev 0.1; WP-79A Rev 0.1; WP-10 Rev 0.1  
**Branch:** `steward/c01-wp79-calendar-drive-correction-contract-v1`

## 1. Purpose

WP-79B translates the WP-79 functional state model and WP-79A open findings into a requirement-level interface and event-phase description. It defines the information and behaviors a future physical design must provide, without selecting a drive take-off, wheel arrangement, corrector, jumper, spring, control axis, geometry, or clock-time correction window.

C-01 remains weekday/date only:
- weekday indication: seven positions;
- date indication: 31 positions;
- no month window, month indication, month state, month indexer, month corrector, annual program, or perpetual-calendar function.

This document is conceptual and non-dimensional. It is not a mechanism drawing, CAD release, or physical safety assessment.

## 2. Functional state and interfaces

The authoritative logical state remains:
- weekday index W: integer 0–6;
- date position D: integer 1–31.

A completed daily indexing event advances both once:
- W' = (W + 1) mod 7;
- D' = (D mod 31) + 1.

Independent correction changes only the selected indication. Shorter-month setting remains a wearer-performed date-only correction after the ordinary daily event: 3, 2, or 1 date advances after 28-, 29-, or 30-day months respectively. No month-length information enters the mechanical state.

### 2.1 Abstract interface register

| Interface | Required input / condition | Required output / behavior | Closure evidence |
|---|---|---|---|
| CAL-IF-01 — daily drive | One valid daily drive event from the eventual going-train interface | Request one weekday and one date index | Source/cadence definition; measured drive event; missed/double-step tests |
| CAL-IF-02 — weekday index | Daily event accepted by calendar | Advance weekday exactly one of seven positions | Full-cycle, wrap, retention and repeatability tests |
| CAL-IF-03 — date index | Daily event accepted by calendar | Advance date exactly one of 31 positions, including 31→1 | Full-cycle, wrap, retention and repeatability tests |
| CAL-IF-04 — weekday correction | User command plus verified correction-ready condition | Advance or retard weekday by one discrete position only | Forward/reverse, wrap, independence and misuse tests |
| CAL-IF-05 — date correction | User command plus verified correction-ready condition | Advance or retard date by one discrete position only | Forward/reverse, wrap, independence and misuse tests |
| CAL-IF-06 — correction inhibit | Actual mechanism phase and engagement state | Prevent correction while indexing/retention is active or uncertain | Mechanism-derived phase analysis and physical interlock/restriction tests |
| CAL-IF-07 — indication retention | Completed index or correction event | Hold each indication in its selected stable position | Disturbance, shock, orientation, wear and retention tests |
| CAL-IF-08 — dial interface | Approved display datum and indication geometry | Legible, correctly registered weekday/date display | Controlled datum, aperture, character, clearance and legibility evidence |
| CAL-IF-09 — recovery/service | Interrupted, incomplete, or uncertain event state | Provide a defined inspection and recovery procedure; do not silently assume completion | Fault-injection, recovery, service and re-phasing tests |

The source, cadence, physical endpoints, and implementation of each interface remain TBD until supported by the going-train and mechanism studies.

## 3. Requirement-level event phases

The following abstract phases are behavioral requirements, not a claim that the eventual mechanism contains sensors, electronic states, or separate physical components.

| Abstract phase | Meaning | Permitted behavior |
|---|---|---|
| READY | No indexing or correction operation is active; both indications are retained in known positions | A daily event may begin; one independent correction may begin if the physical design verifies this state |
| DAILY_INDEXING | Daily drive is actively moving the weekday/date indexing system | Daily event owns the calendar; user correction is inhibited |
| INDEX_SETTLING | Indexing motion has ended but retention/seating/completion is not yet established | No correction; verify stable seating and completion |
| CORRECTION | One selected indication is being manually advanced or retarded | No daily indexing or second correction may overlap |
| CORRECTION_SETTLING | Corrector motion has ended but stable retention is not yet established | No new operation; verify seating and independence |
| FAULT_OR_UNKNOWN | An event was interrupted, a step may be incomplete, or state/retention cannot be confirmed | Inhibit further indexing/correction pending defined inspection and recovery |

A physical implementation may use a different internal arrangement, provided it demonstrates the same externally required behavior and safety properties.

## 4. Event precedence and mutual exclusion

1. A valid daily indexing event and a user correction must not mechanically overlap.
2. While daily indexing, settling, correction, or correction settling is active, any competing user correction or daily event must be physically prevented, rejected, or otherwise handled by a validated mechanism that cannot create partial engagement.
3. If a user correction is requested during an active or uncertain daily event, the requirement-level default is **deny, do not queue**. The user may retry only after the mechanism has independently established READY.
4. If a daily event is presented while correction is active or settling, the mechanism must prevent overlap and preserve a deterministic daily-event outcome. The final architecture must define whether the daily drive is mechanically deferred, safely disengaged, or otherwise handled. No unvalidated buffering or automatic replay is assumed.
5. Two correction commands must not overlap. Date and weekday corrections remain independent in state effect, but the physical control arrangement and any simultaneous-command behavior remain open.
6. A completed event must advance each intended indication exactly once. A partially completed or ambiguous event must not be treated as complete merely because a drive input occurred.

These requirements do not prescribe a universal correction time-of-day. The prohibited phase, if expressed as a time interval in user instructions, must be derived from the actual mechanism's phase, tolerances, operating rate, and validated safe engagement behavior.

## 5. Completion, retention, and recovery

A transition is complete only when:
- the intended indication has reached its next discrete position;
- the non-selected indication has remained unchanged for an independent correction;
- the retaining system has seated and holds the indication under the defined disturbance envelope;
- the mechanism has returned to a verified READY condition.

If indexing or correction is interrupted, jammed, or cannot be confirmed:
- classify the state as FAULT_OR_UNKNOWN;
- inhibit further correction and any operation that could compound an uncertain partial step;
- do not automatically replay the event unless the final mechanism proves that replay is safe and idempotent;
- inspect the actual indication and engagement state;
- restore a known datum using a controlled service/recovery procedure;
- record the cause and verify both indications before return to service.

The exact recovery method, inspection access, phasing marks, and service tooling are open design inputs.

## 6. Conceptual phase diagram

The diagram expresses logical sequencing only. It contains no dimensions, timing scale, gear topology, or physical part assignments.

```mermaid
stateDiagram-v2
    [*] --> READY
    READY --> DAILY_INDEXING: daily event accepted
    DAILY_INDEXING --> INDEX_SETTLING: drive motion ends
    INDEX_SETTLING --> READY: both indications retained / complete
    READY --> CORRECTION: one correction accepted
    CORRECTION --> CORRECTION_SETTLING: corrector motion ends
    CORRECTION_SETTLING --> READY: selected indication retained
    DAILY_INDEXING --> FAULT_OR_UNKNOWN: interruption / uncertain step
    INDEX_SETTLING --> FAULT_OR_UNKNOWN: retention not confirmed
    CORRECTION --> FAULT_OR_UNKNOWN: interruption / uncertain step
    CORRECTION_SETTLING --> FAULT_OR_UNKNOWN: retention not confirmed
    FAULT_OR_UNKNOWN --> READY: inspected and restored to known datum
```

The transition from FAULT_OR_UNKNOWN to READY requires a validated recovery procedure; it is not an automatic software reset.

## 7. Non-dimensional functional block view

```text
Going-train daily drive
          |
          v
  [Daily-event interface] ----                               \
                                > [Calendar indexing function]
                               /              |
User command --> [Correction interface]      +--> [Weekday state: 7 positions]
                 |                            |
                 +--> [Correction inhibit]    +--> [Date state: 31 positions]
                                              |
                                              v
                                  [Retention / stable indication]
                                              |
                                              v
                                      [Dial interface]

[Phase / completion evidence] supervises whether a new operation may be accepted.
[Fault / recovery procedure] governs any interrupted or uncertain event.
```

This is a functional decomposition only. It does not imply separate wheels, separate drive fingers, a particular corrector, a physical sensor, or an electronic controller.

## 8. Required verification cases

| ID | Verification | Required result |
|---|---|---|
| WP79B-T01 | Daily event from READY | Weekday and date each advance exactly once |
| WP79B-T02 | Date natural wrap | 31→1 with one weekday advance |
| WP79B-T03 | Weekday natural wrap | 6→0 with one date advance |
| WP79B-T04 | Date correction in verified READY | Date changes one position; weekday unchanged |
| WP79B-T05 | Weekday correction in verified READY | Weekday changes one position; date unchanged |
| WP79B-T06 | Correction requested during DAILY_INDEXING | Correction cannot engage or cause a partial/double step |
| WP79B-T07 | Correction requested during either settling phase | Correction remains inhibited until READY |
| WP79B-T08 | Daily event presented during CORRECTION | No overlap; deterministic behavior demonstrated by selected architecture |
| WP79B-T09 | Competing correction commands | No overlapping or ambiguous actuation |
| WP79B-T10 | Interrupted daily indexing | Fault/unknown state; no silent completion or unsafe replay |
| WP79B-T11 | Interrupted correction | Fault/unknown state; non-selected indication preserved or restored by controlled procedure |
| WP79B-T12 | Retention disturbance | No unintended indication movement within approved test envelope |
| WP79B-T13 | Recovery and re-phasing | Both indications verified at known positions before READY |
| WP79B-T14 | Low reserve and simultaneous chronograph operation | No stall, unsafe overlap, or unacceptable timekeeping disturbance |
| WP79B-T15 | Shorter-month manual correction | Date-only 3/2/1 steps; no month state or automatic month program |

Software state tests may cover logical transition rules and invariants. Physical phase, interlock, retention, correction force, transient load, and recovery acceptance require an instrumented mechanism prototype. Integrated movement testing must then assess rate, amplitude, reserve, and chronograph interaction under WP-10.

## 9. Open physical architecture decisions

No selection is made for:
- going-train take-off and reduction;
- shared versus separate weekday/date indexing elements;
- drive fingers, cams, star wheels, or equivalent indexing geometry;
- jumper/detent topology, preload, retention force, or materials;
- corrector control allocation, transmission, and direction mapping;
- physical inhibit/interlock or validated operating restriction;
- event duration, phase angle, or time-of-day instruction;
- wheel counts, ratios, modules, dimensions, arbor coordinates, axial stack, plate thickness, bearing/support geometry, tolerances, lubrication, or service access.

Any candidate architecture must be compared against the interfaces and verification cases in this document before geometry is selected.

## 10. Evidence and release boundary

Evidence must remain separated:
- **Logical/software:** state transitions, event precedence rules, invalid input handling, and reference-model invariants.
- **Bench prototype:** actual indexing completion, phase overlap prevention, retention, correction force/torque, interruption behavior, recovery, energy demand, and wear.
- **Integrated movement:** timekeeping disturbance, reserve sensitivity, chronograph interaction, positional behavior, endurance, and service repeatability.

A passing software test or conceptual phase diagram does not prove a physical interlock or safe operating window.

WP-79B is accepted only as a preliminary requirement-level interface contract. It does not authorize dimensioned CAD, architecture freeze, procurement, fabrication, physical testing, PR merge, or deployment.

**Current disposition:** functional and phase requirements documented; physical calendar architecture and all physical safety evidence remain open.
