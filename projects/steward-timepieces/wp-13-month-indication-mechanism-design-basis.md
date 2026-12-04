# STEWARD C-01 — WP-13 Month Indication Mechanism Design Basis

- **Document ID:** SEB-C01-WP-13
- **Revision:** 0.2
- **Status:** Approved scope direction; architecture trade study issued, physical mechanism and geometry open
- **Supersedes:** The month-indication scope-decision portion of WP-12 Rev 0.1 only
- **Software:** `tools/c01_month_indication.py`
- **Verification:** `tools/test_c01_month_indication.py`
- **Related authorities:** C-01 Requirements, WP-07, WP-12, WP-10 energy transmission, WP-11 chronograph, WP-09 balance/timekeeping

## 1. Scope decision

A dedicated **12-position mechanical month indication is now included in the C-01 design scope**. The preferred display is a month name visible through a dedicated dial window. The month mechanism must be designed into the movement architecture and dial-side stack from the outset.

This decision does **not** silently upgrade C-01 to an annual or perpetual calendar. Month indication, month-length programming, leap-year handling, and automatic short-month correction are separate functions and shall be specified and verified independently.

C-01 indication scope is now:
- hours and minutes;
- weekday (seven positions);
- date (1–31);
- month (twelve positions, preferred month-name window);
- mechanical chronograph (seconds, minutes and hours);
- continuous running seconds remains desired, subject to dial/package review.

## 2. Functional requirement

The month indication shall:
1. Show one of twelve month labels in a dedicated aperture.
2. Advance exactly one month position at a valid month-boundary event.
3. Wrap December to January.
4. Permit controlled independent month correction.
5. Retain its position under normal wrist shock, handling and chronograph operation.
6. Have a mechanically defined correction-permission state and documented setting procedure.
7. Be serviceable without destructive disassembly.
8. Remain within the approved energy, thickness, diameter, hand-stack and reliability budgets.

The month index is a state from 0 to 11. This software convention does not prescribe a physical 12-tooth star, gear tooth count, cam profile, or component dimensions.

## 3. Architecture candidates

The comparative evaluation and preliminary work allocation are controlled by [WP-14 Calendar Architecture Trade Study](wp-14-calendar-architecture-trade-study.md). WP-14 advances Candidate A as the low-complexity reference and Candidate B as the preferred development challenger; this is not a final architecture selection.

### A — Twelve-position month star / disc with independent corrector
A 12-position month disc or ring is retained by a jumper and advanced by a monthly actuator. A separate corrector provides month setting. This is the simplest display mechanism and a useful packaging baseline.

### B — Month indicator driven by an annual program
A month disc is indexed by a calendar program that also represents month lengths. This may coordinate 28/29/30/31-day date behavior. It adds program cams, levers, sensing contacts and correction complexity. The annual program and leap-year policy require a separate trade study.

### C — Manually corrected month indication
The month disc is advanced by a dedicated corrector at each month boundary. This avoids claiming automatic month-length recognition but increases user interaction and risk of month/date desynchronization.

**No option is selected or frozen by this document.** The next design study shall compare A/B/C against reliability, user operation, energy, thickness, component count, correction safety, square-package fit and serviceability. A must not be described as automatically tracking real calendar months unless a verified month-boundary drive is defined.

## 4. Interface and event definition

The month indication receives a single logical `MONTH_ADVANCE` event. The physical source of that event is unresolved. Candidates include:
- an annual calendar program cam sensing month length;
- a manually commanded month corrector;
- another mechanically verified month-boundary output.

A simple 31-day date wheel cannot by itself generate correct real-world month boundaries for all months. The month indication must not be advanced only by a generic 31-day rollover and then represented as a true calendar month.

The month subsystem interfaces with:
- date and weekday indexing;
- crown/stem and corrector architecture;
- dial aperture, dial feet and display datum;
- movement bridges and service access;
- going-train energy take-off and intermittent-load budget;
- chronograph mechanism clearance and operating load;
- balance amplitude/rate verification.

## 5. Date and leap-year boundary

The C-01 baseline date indication remains a 1–31 date mechanism until a separate annual-calendar decision is approved. If C-01 adopts automatic month-length programming, the program must distinguish February in common years and leap years and correctly handle 30-day months. A perpetual-calendar claim would additionally require a defined century/year-cycle policy and long-term correction logic; this is explicitly outside the present scope.

The software model accepts month length as an explicit input. It does not calculate leap years or prove a physical cam program.

## 6. Energy and load accounting

Measure independently:
- month jumper holding drag;
- month indexing energy and peak torque;
- corrector energy and peak force;
- simultaneous month/date/weekday indexing load;
- month changeover with chronograph stopped and running;
- amplitude and rate disturbance at full, intermediate and low reserve.

The idealized annual month-index energy bookkeeping is twelve times the measured energy per monthly index event. This arithmetic is not a substitute for measured peak torque, transient duration, idle drag, or the energy of any annual program cam.

## 7. Packaging and serviceability

Reserve a month-display aperture and component envelope in the dial-side stack study. Compare month disc versus ring for:
- radial and axial envelope;
- label size, legibility and alignment;
- inertia and jumper load;
- interference with chronograph counters, hands and correctors;
- bridge access, disassembly sequence and replacement;
- tolerance stack, backlash and visible positioning error.

Month labels shall be replaceable or reworkable without changing the indexing geometry where practical. Provide a positive assembly datum and an unambiguous January reference position.

## 8. Acceptance criteria

- Exactly twelve distinct month states; no skipped or double index in commanded event testing.
- December-to-January wrap is correct.
- Month correction changes only the month state.
- Correction is physically blocked or safely inhibited outside a verified permission state.
- Month indication remains aligned after repeated cycling and approved shock/endurance testing.
- Month mechanism energy and peak load are measured at named interfaces.
- No unacceptable timekeeping disturbance with chronograph off/on.
- Dial aperture, hand-stack, bridge and square-package clearances meet released tolerances.
- Service removal/replacement restores month phase and display alignment.

Numerical tolerances, spring forces, torque, energy, materials, dimensions and endurance cycles remain TBD pending geometry and test evidence.

## 9. Engineering limitations and release gates

The executable state model is functional logic only. It is not a physical month cam, gear train, contact solver, tolerance model, dynamics model, or prototype validation.

Release sequence:
1. Complete the comparative layout of A and B under WP-14 using a common movement envelope, dial aperture and datum scheme; return for architecture selection.
2. Define the physical source and phase of `MONTH_ADVANCE`.
3. Create controlled component and interface records.
4. Establish dial aperture and movement envelope.
5. Generate dimensioned geometry and tolerance stacks.
6. Measure month indexing force, torque and energy.
7. Validate correction safety and date/weekday/month synchronization.
8. Verify chronograph and timekeeping interaction.

No annual-calendar or perpetual-calendar performance claim is authorized until its mechanism is designed and tested.
