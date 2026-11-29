# STEWARD C-01 — WP-14 Calendar Architecture Trade Study

- **Document ID:** C01-WP-14
- **Revision:** 0.1
- **Status:** Preliminary trade study; no physical architecture selected
- **Inputs:** C-01 Requirements Rev 0.2; WP-12 Rev 0.2; WP-13 Rev 0.1
- **Interfaces:** WP-07 dial/display; WP-08 winding; WP-09 balance/timekeeping; WP-10 gear train/energy; WP-11 chronograph
- **Design constraint:** square movement concept; all packaging conclusions remain unverified until controlled dimensions exist

## 1. Decision to be made

Select a mechanically realizable architecture for the C-01 weekday, date and twelve-position month indication. The month-name window is the preferred month display. The architecture must define how a real month boundary is detected and how month, date and weekday remain synchronized.

The month display requirement does not itself require an annual or perpetual calendar. This study compares three distinct user/mechanical strategies and does not silently upgrade the product scope.

## 2. Functional baseline

- Weekday advances once per elapsed day.
- Date displays 1–31.
- Month indication has twelve indexed states and a month-name display.
- December advances to January.
- Date, weekday and month correction must have explicit, safe mechanical permissions.
- A 31-day date wheel alone cannot identify 28-, 29- or 30-day month ends.
- Month and date mechanisms must not impose unacceptable load on the going train or disturb timekeeping.
- Calendar mechanisms must coexist with the chronograph and remain serviceable.

## 3. Candidate architectures

### Candidate A — Twelve-position month indicator with manually commanded monthly advance

A dedicated twelve-position month disc/ring, jumper and corrector. At the end of each month, the wearer uses the prescribed correction operation to advance the month and correct the date where needed. Weekday continues its daily progression.

**Advantages:** lowest program complexity; independent month display; potentially low part count; straightforward month-name aperture and service access.

**Disadvantages:** monthly user action; risk of forgotten or duplicated correction; date/month synchronization depends on user procedure; does not provide automatic month-length handling.

### Candidate B — Annual-calendar program driving date and month

A mechanical month-length program coordinates the 30/31-day transitions and February's shorter month, with a month indicator indexed at each programmed month boundary. A conventional annual-calendar implementation generally requires a manual correction after February; it is not a perpetual calendar.

**Advantages:** automatic month progression; automatic handling of 30- and 31-day months; integrated month/date relationship; fewer recurring user corrections.

**Disadvantages:** more cams, levers, sensing contacts and correction states; more demanding tolerance and phase control; added intermittent load and thickness; February correction remains necessary unless leap-year logic is added.

### Candidate C — Perpetual-calendar program

A mechanical year-cycle program includes month lengths and leap-year state, with month/date indications driven from that program.

**Advantages:** highest calendar automation; month/date progression can follow the programmed leap-year cycle without annual February correction.

**Disadvantages:** highest part-count and programming complexity; more difficult correction and safety logic; increased energy, thickness, adjustment and service burden; century/year-cycle policy must be explicitly defined before any perpetual-calendar claim.

## 4. Preliminary weighted trade matrix

Scoring convention: 1 = poor, 3 = acceptable/mixed, 5 = strong. Weights and scores are engineering judgments for screening only; they are not measured results or a final selection. Higher is better.

| Criterion | Weight | A: Manual monthly | B: Annual program | C: Perpetual |
|---|---:|---:|---:|---:|
| Calendar automation / low user burden | 20% | 1 | 4 | 5 |
| Mechanical simplicity / part count | 15% | 5 | 3 | 1 |
| Energy and transient-load potential | 10% | 5 | 3 | 2 |
| Thickness / square-package feasibility | 15% | 5 | 3 | 1 |
| Correction safety / synchronization | 15% | 2 | 3 | 2 |
| Serviceability / adjustment | 10% | 5 | 3 | 1 |
| Long-term calendar correctness | 15% | 2 | 4 | 5 |
| **Weighted score / 5** | **100%** | **3.20** | **3.35** | **2.75** |

Weighted score is the sum of (weight × rating). The narrow difference between A and B is not decision-grade: it reflects unverified judgments and should not be used as an approval.

## 5. Preliminary engineering disposition

**Advance Candidate A as the low-complexity reference package and Candidate B as the preferred development challenger. Do not develop Candidate C beyond a bounded feasibility note until C-01 packaging, energy and service constraints are understood.**

This is a work-allocation decision, not a final movement architecture selection.

The user's stated preference for a useful mechanical month indication is met by all three candidates. Candidate B is the strongest path if the intended experience is a month display that advances automatically at the correct real-world month boundary. Candidate A remains the fallback if annual-program complexity is incompatible with the square movement, chronograph, energy budget or service target.

## 6. Required investigations before selection

1. **Display/package study:** compare month disc and ring; reserve aperture, label width, dial datum, bridge access, hand-stack and chronograph-counter clearance.
2. **Month-boundary source:** define the actual date/month sensing and drive path. Do not derive month change from a generic 31-day date-wheel wrap.
3. **Annual-program kinematics:** for Candidate B, map 12 month states and 28/29/30/31-day behavior; identify February correction and the exact mechanical state transitions.
4. **Correction safety:** define crown/pusher positions, direction, simultaneous correction behavior, phase inhibit and safe-setting window.
5. **Energy budget:** measure idle drag, indexing energy, peak torque and event duration at named WP-10 interfaces.
6. **Timekeeping disturbance:** compare amplitude and rate with calendar idle, date changeover, month changeover, and chronograph stopped/running under WP-09.
7. **Square package:** produce a dimensioned envelope and tolerance stack only after the actual dial and movement datum scheme is released.
8. **Service review:** define assembly phase, January reference, correction reset, lubrication, wear parts and replacement access.

## 7. Calendar event model and state ownership

The logical event sequence shall distinguish:
- `DAY_ADVANCE`: advances weekday and date.
- `MONTH_BOUNDARY`: generated only by a verified calendar program or an explicit manual correction action.
- `MONTH_ADVANCE`: advances the twelve-position month indication exactly once per accepted boundary event.
- `DATE_CORRECTION`: changes date under a verified permission state.
- `MONTH_CORRECTION`: changes month under a verified permission state.
- `WEEKDAY_CORRECTION`: changes weekday under a verified permission state.

A date correction must not silently advance weekday. A month correction must not silently change date or weekday. Any architecture that couples these operations must document the coupling and provide a verified correction procedure.

## 8. Verification and acceptance plan

| Verification | Method | Acceptance |
|---|---|---|
| Twelve-state month cycle | Instrumented full cycle | Exactly 12 distinct states; no missed/double index |
| Month boundary | Test 28, 29, 30 and 31-day program inputs | Month changes exactly once at each defined boundary |
| Annual sequence | Simulate common and leap-year month-length schedules | Month/date/weekday state remains synchronized |
| December wrap | December boundary test | December → January; date resets correctly |
| Correction | Phase-swept corrector misuse test | No tooth clash, partial index, damage or unintended coupled correction |
| Energy | WP-10 measurement | Meets approved budget with uncertainty accounted for |
| Timekeeping | WP-09 calendar-on/off and chronograph-on/off matrix | Within approved amplitude/rate disturbance limits |
| Package | Controlled CAD stack and interference review | Positive clearance at released tolerance limits |
| Service | Disassembly/reassembly and phase restoration | Display alignment and indexing restored within released limits |

No numerical mechanical tolerances, forces, torques, energy limits, thickness limits or endurance counts are invented in this study. These require dimensioned design and controlled measurement.

## 9. Open risks

- The current 1–31 date mechanism has no verified month-length program.
- Candidate B may compete with the chronograph for axial and radial space in the square package.
- Additional calendar load may reduce reserve or disturb amplitude, especially during simultaneous calendar and chronograph events.
- Quickset phase and correction safety are unknown until actual geometry and motion are defined.
- A month-name disc/ring requires legibility, print/engraving, indexing and display datum control.
- Leap-year behavior is outside the current month-display requirement and must be separately approved.

## 10. Gate recommendation

Do not select an architecture from the weighted matrix alone. Proceed with a controlled comparative layout of A and B using the same movement envelope, dial aperture, datum system and interface assumptions. Return to architecture review with:
- dimensioned envelope comparison;
- event/kinematic state diagrams;
- component-count and service sequence;
- measured or bounded energy estimates with provenance;
- chronograph and escapement clearance review;
- explicit user-setting and correction procedure.

**Current disposition:** Candidate A reference / Candidate B challenger. No annual-calendar, perpetual-calendar, or physical month-drive design is released.
