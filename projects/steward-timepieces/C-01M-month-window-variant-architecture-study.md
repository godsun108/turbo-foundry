# C-01M — Month-Window Variant Architecture Study

**Document ID:** C01M-WP-01  
**Revision:** 0.1  
**Status:** Preliminary variant charter and architecture comparison; no mechanism selected  
**Program:** STEWARD C-01M  
**Date:** 2026-12-08  
**Relationship:** Separate variant study; preserves C-01 weekday/date-only scope

## 1. Purpose

C-01M explores a month-window expression of the STEWARD C-01 square automatic chronograph. It is a distinct variant, not a revision to the original C-01 requirements.

The design intent is to retain the C-01 family's chronograph-first character and weekday/date display while adding a dedicated month indication. The month window is a functional complication with a defined state, correction method, retention requirements, and verification plan—not merely a printed dial label.

C-01 remains month-free. WP-78 and WP-79 remain the controlling C-01 weekday/date-only work packages. No month component, interface, aperture, or CAD reservation may be added to C-01 through this study.

## 2. Variant intent and inherited assumptions

C-01M may inherit the C-01 visual language and, subject to later verification, the square automatic chronograph concept:
- central chronograph seconds;
- independent running seconds;
- 30-minute and 12-hour chronograph totalizers;
- weekday and date indications;
- a dedicated month window.

The existing chronograph architecture, available axial/radial envelope, energy budget, calendar take-off, and dial aperture locations are not presumed to have sufficient capacity. Every inheritance is provisional until interface and packaging evidence confirms it.

No dial position, window shape, month typography, movement thickness, gear ratio, tooth count, dimension, material, tolerance, or spring specification is selected here.

## 3. Functional month indication

The month indication shall represent twelve named calendar states, January through December, with a single unambiguous state visible through a dedicated aperture.

The preliminary logical state is:
- month index: 0 through 11;
- displayed month: one of twelve controlled labels;
- correction operation: a deliberate one-month forward or reverse step;
- retention: the displayed month remains stable between commanded changes.

The month state is separate from the C-01 weekday/date state. This charter does not require a perpetual calendar, leap-year program, automatic month-length recognition, or automatic date correction.

The display convention (full names, abbreviations, or another legible representation), direction of correction, control allocation, and changeover timing remain open.

## 4. Architecture candidates

### M1 — Independent twelve-position month wheel (manual monthly correction)

A dedicated twelve-state wheel or disc drives the month aperture. The wearer advances or reverses the month indication as part of the monthly calendar-setting procedure. The existing weekday/date mechanism remains functionally independent.

**Advantages**
- Lowest conceptual coupling to the weekday/date mechanism.
- Does not require the movement to identify 28-, 29-, 30-, or 31-day months.
- Preserves the simple 31-position date behavior already defined for C-01.
- Month mechanism can be developed and tested as a distinct module.

**Risks and evidence required**
- A deliberate, reliable monthly correction procedure must be defined.
- Month correction must not disturb weekday/date or chronograph operation.
- The twelve-position detent/retention and correction control require physical validation.
- User setting burden is higher than an automatically advanced month display.

### M2 — Month step coupled to an explicit month-end setting action

The month wheel remains a twelve-state module, but a dedicated wearer action used during month-end correction also advances the month indication exactly once. Ordinary date correction must not advance the month.

**Advantages**
- Can coordinate month and date setting without a full annual program.
- Avoids month-length sensing in the automatic daily drive.
- Potentially reduces separate setting actions.

**Risks and evidence required**
- The mechanism must distinguish an intentional month-end operation from ordinary date correction.
- An explicit control mode, sequence, or separate input may be required.
- Misoperation could cause a missed or duplicate month step.
- Month/date synchronization and recovery procedures require exhaustive testing.

### M3 — Annual calendar program

A twelve-month program element, cam, or equivalent calendar logic determines month transitions and may coordinate date behavior for different month lengths.

**Advantages**
- Greater automation and reduced monthly wearer intervention.
- Provides a path toward an annual-calendar complication if that becomes a deliberate product goal.

**Risks and evidence required**
- Substantially greater mechanical complexity and packaging demand.
- Requires a complete month-length program and a defined leap-year policy if February is to be handled automatically.
- Additional load, friction, correction interactions, and chronograph interference must be measured.
- Must not be described as perpetual unless leap-year behavior and century exceptions are actually implemented and validated.

M3 is a separate complexity tier and is not the default interpretation of “month window.”

## 5. Preliminary comparison

| Criterion | M1: independent manual | M2: coupled setting action | M3: annual program |
|---|---|---|---|
| Month display | 12 states | 12 states | 12 states plus program |
| Automatic month advance | No | Only through deliberate setting action | Yes, program-controlled |
| Month-length sensing | None | None | Required |
| Weekday/date coupling | None by contract | Controlled only during explicit month-end action | Program-dependent |
| Mechanism complexity | Lowest conceptually | Medium | Highest |
| Wearer intervention | Monthly | Monthly, coordinated | Reduced |
| Primary validation risk | Correct manual setting and retention | Correct action discrimination and synchronization | Program correctness, load, correction, and reliability |

No candidate is selected by this document. M1 is the reference low-complexity baseline for further comparison because it adds a real month window without silently turning C-01M into an annual or perpetual calendar.

## 6. Functional interface requirements

| Interface | Required behavior | Closure evidence |
|---|---|---|
| C01M-MON-01 — month state | Twelve distinct ordered month states | Exhaustive state-cycle test |
| C01M-MON-02 — month display | One state is legible and unambiguous at the aperture | Controlled dial/display specification and legibility review |
| C01M-MON-03 — month correction | Deliberate forward/reverse one-step correction | Direction, wrap, and independence tests |
| C01M-MON-04 — retention | Month state remains indexed between corrections | Detent/retention testing under measured disturbance |
| C01M-MON-05 — calendar independence | Month correction does not alter weekday/date | Integrated state and physical isolation tests |
| C01M-MON-06 — chronograph coexistence | Month mechanism does not compromise chronograph function | Instrumented load, clearance, and operating tests |
| C01M-MON-07 — setting safety | Correction is possible only in a verified safe mechanical state or under a validated restriction | Mechanism-derived engagement analysis and misuse tests |

A software permission flag is not evidence of a physical interlock. No safe correction time window is assumed.

## 7. Verification plan

The later implementation must test:
1. all twelve month states in sequence and correct wrap from December to January;
2. forward and reverse month correction;
3. one-step indexing with no missed or duplicate state;
4. retention between corrections and under measured disturbance;
5. month correction independence from weekday and date;
6. month-setting behavior at each month boundary under the selected user procedure;
7. no unintended month movement during ordinary daily changeover or ordinary date correction for M1;
8. correct action discrimination and synchronization for M2, if selected;
9. month-length and leap-year program behavior for M3, if selected;
10. chronograph operation, energy, rate, amplitude, and calendar-changeover disturbance with the month module installed;
11. dial aperture alignment, legibility, and clearance;
12. correction safety, service access, and recovery from incorrect setting.

Software tests establish logical state behavior only. Physical acceptance requires instrumented mechanism evidence.

## 8. CAD and configuration boundaries

C-01M shall have its own component identifiers, interface register entries, requirements, and CAD assembly namespace. No C-01 CAD file or C-01 active interface register may be modified to reserve month geometry.

Until controlled source data exists, C-01M may use only dimensionless functional placeholders for the month state, month wheel/disc, correction input, retention element, and dial aperture. No dimensions or physical locations are authorized.

The month display and mechanism must be assessed against the full chronograph/calendar stack, but no available envelope is assumed.

## 9. Open decisions

- M1, M2, or M3 architecture selection;
- month display typography and aperture form;
- month window location and dial hierarchy;
- month correction control and wearer setting procedure;
- month state retention architecture;
- month changeover timing, if any automatic action is later selected;
- mechanical take-off and energy budget;
- axial/radial packaging and service access;
- integration effects on chronograph and timekeeping;
- leap-year policy, only if M3 is pursued.

## 10. Release boundary

This is a preliminary variant charter and architecture comparison only. It does not select a mechanism, authorize dimensioned CAD, change C-01, authorize procurement or fabrication, or authorize merge/deployment.

**Current disposition:** C-01M is established as a separate month-window variant study. M1 is the low-complexity reference candidate; no architecture is yet approved.
