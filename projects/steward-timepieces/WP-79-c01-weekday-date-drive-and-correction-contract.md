# WP-79 — C-01 Weekday/Date Drive and Independent Correction Contract

**Document ID:** C01-WP-79  
**Revision:** 0.1  
**Status:** Preliminary functional/interface contract; mechanism architecture and geometry open  
**Program:** STEWARD C-01  
**Date:** 2026-12-08  
**Predecessor:** WP-78 — C-01 Weekday/Date-Only Scope and CAD Handoff Reconciliation  
**Branch:** `steward/c01-wp79-calendar-drive-correction-contract-v1`

## 1. Purpose and authority

WP-79 defines the functional behavior and evidence required to close the C-01 weekday/date drive and independent correction interfaces. It does not select a physical calendar architecture, drive take-off, corrector layout, gear train, jumper, spring, or control axis.

WP-78 remains the controlling scope decision: C-01 has a seven-state weekday indication and a 31-position date indication. There is no month window, month display, month indexer, month corrector, annual program, or perpetual-calendar function. Month-related legacy research is not an input to this work package.

## 2. Authoritative mechanical state

The active mechanical calendar state is exactly:

- weekday index (W\), integer 0 through 6;
- date position (D\), integer 1 through 31.

No month index or month length is stored in the movement state.

A daily indexing event advances both indications exactly once:

- (W' = (W + 1) \bmod 7\)
- (D' = (D \bmod 31) + 1\)

The transition is identical regardless of the real-world month length. Date 31 advances to date 1 as the natural 31-position wheel wrap. The weekday advances once at every daily event, including that wrap.

The equations define functional behavior only. They do not define tooth counts, drive ratios, finger geometry, cam profiles, jumper force, event timing, or physical dimensions.

## 3. Shorter-month manual setting procedure

A conventional 31-position date indication does not identify the length of the current month and does not automatically stop at day 28, 29, or 30.

After a shorter month, the wearer manually advances the date indication to 1 after the final calendar day:

| Completed month length | Required manual date advances |
|---:|---:|
| 28 days | 3 |
| 29 days | 2 |
| 30 days | 1 |
| 31 days | 0 |

This table is a user-setting procedure and test scenario, not a month-length input to the movement. The weekday is not corrected as part of this procedure; it continues its ordinary daily progression.

The physical date-correction mechanism must be capable of the required direction and number of discrete steps. Its control, travel, detent, and safe operating state remain open pending mechanism design and validation.

## 4. Independent correction contract

The functional contract requires that correction of one indication leaves the other unchanged.

| Operation | Required state change | Invariant |
|---|---|---|
| Correct weekday forward/backward | (W'=(W\pm1)\bmod7\) | (D'=D\) |
| Correct date forward/backward | (D'=((D-1\pm1)\bmod31)+1\) | (W'=W\) |
| Daily changeover | Advance both indications once | Both state transitions occur exactly once |

Correction direction is expressed as a logical increment/decrement. It does not prescribe crown rotation, pusher direction, or control assignment.

A correction operation must be rejected by the functional reference model unless a safe-correction permission is explicitly supplied by the test harness. That software permission is a test precondition only. It is not evidence of a physical interlock, does not determine a safe clock-time window, and must never be treated as a substitute for a mechanism-verified inhibit or validated operating restriction.

## 5. Functional interfaces

The following interface contracts are required. Physical endpoints and implementation remain open.

| Interface | Functional contract | Required closure evidence |
|---|---|---|
| CAL-IF-01 — weekday drive | One daily event advances weekday by one of seven states | Seven-state cycle, wrap, missed/double-step and retention tests |
| CAL-IF-02 — date drive | One daily event advances date by one of 31 positions | Full 31-state cycle, 31→1 wrap, missed/double-step and retention tests |
| CAL-IF-03A — weekday correction | Correct weekday without changing date | Forward/reverse correction, wrap and independence tests |
| CAL-IF-03B — date correction | Correct date without changing weekday | Forward/reverse correction, wrap and independence tests |
| CAL-IF-03C — correction permission | Prevent correction in an unsafe mechanical engagement state | Mechanism-derived phase analysis, interlock or validated restriction, misuse tests |
| CAL-IF-04 — dial interface | Weekday/date indications align with their controlled apertures | Approved display datum, aperture and character requirements, clearance and legibility evidence |

The calendar drive source and daily cadence must be reconciled with WP-10. The calendar's effect on rate, amplitude, reserve, and chronograph operation must be measured under the WP-09/WP-10 protocols. No generic movement dimensions or loads may be substituted for C-01 evidence.

## 6. Reference model authority and software boundary

The C-01 mechanical state reference is `tools/c01_calendar_model.py`. Its `CalendarState`, `daily_changeover`, `correct_date`, and `correct_weekday` behavior express the 31-position/seven-position state contract.

The month-length scenario helper `month_end_correction_steps` may be used to test the manual setting procedure. It must not be wired into the daily mechanical transition or introduced as a persistent movement state.

The separate `tools/c01_calendar.py` helper accepts supplied month length for calendar-state scenario calculations. Such scenario behavior is not the mechanical drive authority. Any future changes to that helper must preserve the distinction between test context and the actual 31-position movement behavior.

The boolean correction-permission argument in the reference model is a guard for software tests only. It does not simulate a physical interlock or prove safety.

## 7. Verification matrix

| Test ID | Test | Acceptance criterion |
|---|---|---|
| WP79-T01 | Full weekday cycle | Seven daily events return to the initial weekday |
| WP79-T02 | Full date cycle | Thirty-one daily events return to the initial date |
| WP79-T03 | Joint daily cycle | Each daily event advances weekday and date exactly once |
| WP79-T04 | Date wrap | Date 31 advances to 1 without skipping or double stepping |
| WP79-T05 | Weekday wrap | Weekday 6 advances to 0 |
| WP79-T06 | Date correction independence | Date changes by one; weekday remains identical |
| WP79-T07 | Weekday correction independence | Weekday changes by one; date remains identical |
| WP79-T08 | Correction direction | Forward and reverse operations wrap correctly |
| WP79-T09 | Correction permission guard | Correction without explicit test permission is rejected |
| WP79-T10 | Shorter-month procedure | 28/29/30-day scenarios require 3/2/1 manual date advances respectively; weekday is unchanged by those corrections |
| WP79-T11 | No month state | Active mechanical state and daily transition contain no month index or month-length program |
| WP79-T12 | Repeatability | Repeated cycles show no logical missed or duplicate transition |

Software tests verify state logic only. Physical acceptance additionally requires instrumented prototype evidence for indexing, retention, correction forces, engagement, safety, energy, and timekeeping.

## 8. Open engineering decisions

The following remain unresolved and must not be inferred:

- daily drive take-off and reduction architecture;
- date and weekday drive-finger or equivalent indexing geometry;
- whether the indications share a drive element or use separate indexing stages;
- date and weekday jumper architecture, preload, and retention;
- correction control allocation and transmission;
- correction engagement and safe-state interlock;
- calendar changeover phase and duration;
- radial/axial envelopes, datums, tolerances, and service access;
- measured torque, peak force, energy, and timekeeping disturbance.

No gear ratios, tooth counts, dimensions, coordinates, spring rates, materials, lubrication values, or numerical tolerances are released by WP-79.

## 9. CAD handoff rules

CAD may represent named functional placeholders for weekday drive, date drive, weekday correction, date correction, and dial interfaces. Until controlled geometry is available, these are non-dimensional placeholders only.

No month-related component, aperture, disc/ring, axis, swept volume, interface, or reservation may enter the active C-01 CAD handoff. No physical layout candidate is selected by this work package.

## 10. Acceptance and release boundary

WP-79 is acceptable as a preliminary functional contract when:

1. the mechanical state is limited to weekday index 0–6 and date position 1–31;
2. daily changeover advances both indications exactly once;
3. independent correction preserves the non-selected indication;
4. shorter-month handling is a manual date-setting procedure only;
5. correction permission is clearly distinguished from a verified physical safety mechanism;
6. the verification matrix is implemented in tests;
7. CAD and interface placeholders contain no month-related content;
8. all physical values remain TBD pending controlled source data and measurement.

WP-79 does not authorize a dimensioned design, dial selection, procurement, fabrication, merge, or deployment. The next physical-design gate is evidence-backed closure of the drive, correction, retention, safety, energy, and packaging interfaces.

**Current disposition:** preliminary functional contract. No physical calendar mechanism, geometry, correction safety window, measured load, or prototype performance is claimed.
