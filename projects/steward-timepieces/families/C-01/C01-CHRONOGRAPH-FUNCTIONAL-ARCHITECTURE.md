# C-01 Chronograph Functional Architecture

- **Document ID:** C01-CFA-001
- **Revision:** 0.1
- **Status:** Functional baseline for engineering review; no physical mechanism selected
- **Family:** C-01 square automatic chronograph
- **Authority:** C-01 requirements, family brief C01-FAB-001, FAC-001, STEWARD Horological Magna Carta

## 1. Purpose and boundary

Define what the C-01 chronograph must do, the states it may occupy, the permitted user-command sequences, the observable elapsed-time behavior, and the functional energy/failure boundaries. This document does not select a column wheel, cam, vertical clutch, horizontal coupling, counter drive, hammer, or reset architecture.

Chronograph priority is preserved. Required indications remain distinct:
- central chronograph seconds;
- separate continuous running seconds;
- 30-minute elapsed-time totalizer;
- 12-hour elapsed-time totalizer.

The calendar indications (weekday, date and twelve-position month) are separate functions and must not be driven, reset, or logically coupled by chronograph commands.

## 2. Functional requirements

| ID | Requirement | Verification |
|---|---|---|
| C01-CHR-F-001 | Start initiates elapsed-time measurement from the stopped state. | Functional sequence test |
| C01-CHR-F-002 | Stop arrests elapsed-time indication while preserving the measured interval. | Stop/hold test |
| C01-CHR-F-003 | Restart resumes measurement from the held value without losing accumulated elapsed time. | Stop/restart test |
| C01-CHR-F-004 | Reset returns all chronograph indications to their defined zero positions only when stopped. | Reset interlock and zero test |
| C01-CHR-F-005 | Central chronograph seconds indicates elapsed seconds. | Rate/indication correlation |
| C01-CHR-F-006 | Minute totalizer records elapsed minutes through a 30-minute cycle. | 30-minute rollover test |
| C01-CHR-F-007 | Hour totalizer records elapsed hours through a 12-hour cycle. | 12-hour rollover test |
| C01-CHR-F-008 | Running seconds continues independently of chronograph state. | Chronograph-on/off test |
| C01-CHR-F-009 | Chronograph operation does not alter weekday, date, or month state. | Concurrent calendar regression |
| C01-CHR-F-010 | Repeated command sequences do not create unintended counter motion, loss, or reset. | Cycle/endurance test |

The indication ranges and rollover conventions are functional display requirements, not yet a complete gear-ratio specification. Counter carry behavior, hand alignment tolerances, and any indication beyond 12 hours require a controlled detailed design decision.

## 3. State model

States:
- **RESET / ZERO:** chronograph stopped; all elapsed-time indications at their defined zero.
- **RUNNING:** elapsed-time train engaged and indications advancing.
- **STOPPED / HELD:** elapsed-time train arrested; accumulated value retained.
- **RESETTING:** transient mechanical operation returning indications to zero; must terminate in RESET / ZERO.

Permitted transitions:

| Current state | User command | Next state | Required effect |
|---|---|---|---|
| RESET / ZERO | Start | RUNNING | Begin elapsed-time accumulation |
| RUNNING | Stop | STOPPED / HELD | Arrest and retain current value |
| STOPPED / HELD | Start / restart | RUNNING | Resume from retained value |
| STOPPED / HELD | Reset | RESETTING → RESET / ZERO | Return all chrono indications to zero |
| RUNNING | Reset | Rejected / inhibited | No unintended zeroing while running |
| RESET / ZERO | Reset | RESET / ZERO | Remain at zero; no harmful motion |

A second Start command while RUNNING and a Stop command while already stopped must be mechanically benign and must not introduce an unintended state change. Exact pusher feel and command arbitration are later human-interface decisions.

## 4. Elapsed-time behavior

The central chronograph seconds indication advances while RUNNING and remains stationary while STOPPED / HELD. The 30-minute totalizer advances on the defined minute carry event. The 12-hour totalizer advances on the defined hour carry event. The carry chain must be verified over repeated cycles, including transitions at 59/60 seconds, 29/30 minutes and 11/12 hours.

The display must make it possible to distinguish elapsed-time indications from continuous running seconds in ordinary viewing. No dial-side placement, hand stack, register position, counter hand length, or dial geometry is selected here.

## 5. Functional energy path

Candidate functional path (not a selected physical layout):

**Mainspring/barrel → going train → chronograph drive take-off → controllable coupling → chronograph seconds drive → seconds-to-minute carry → minute totalizer → hour carry → hour totalizer.**

The ordinary going train also drives the independent running-seconds indication. The coupling/control system must allow the chronograph train to be started and stopped without stopping the timekeeping train. Reset energy is supplied through a separately controlled reset action; its source, storage, and transmission remain TBD.

Required energy investigations:
1. Measure base timekeeping load with chronograph OFF.
2. Measure incremental load in RUNNING, including both totalizers.
3. Measure transient start, stop and reset loads.
4. Check amplitude/rate impact at full, intermediate and low mainspring torque.
5. Verify no calendar-drive interference during month, date and weekday changes.
6. Determine whether the chronograph drive requires an independent energy store or torque-management feature.

No torque, power, reserve, amplitude, or rate result is asserted until measured under WP-28 methods.

## 6. Control and safety invariants

- Chronograph reset is permitted only in STOPPED / HELD or RESET / ZERO.
- Running seconds is never gated by chronograph start/stop.
- Calendar state is never changed by chronograph commands.
- All chrono indications must return to mutually consistent zero.
- A failed or incomplete reset must not be represented as a successful zero state.
- User commands must not cause uncontrolled simultaneous engagement and reset.
- The movement must remain serviceable; detailed safe disassembly and adjustment procedures are TBD.

## 7. Failure-mode register

| Failure mode | Observable effect | Detection / verification | Required design response |
|---|---|---|---|
| Coupling slip | Chronograph loses time relative to elapsed interval | Compare indication to calibrated reference under load | Define engagement margin and inspect wear |
| Coupling drag when OFF | Increased timekeeping load or unwanted chrono motion | OFF-state torque and motion test | Define disengaged clearance / isolation |
| Incomplete start | Delayed, intermittent or absent chrono motion | Repeated start tests at torque extremes | Positive, repeatable engagement |
| Incomplete stop | Residual hand/counter movement | Stop-hold test | Reliable arrest without rebound |
| Counter carry failure | Minute/hour totalizer misses or double-counts | Boundary-cycle test | Controlled carry geometry and indexing |
| Reset hammer/return failure | One or more indications fail to reach zero | Repeated zero-return measurement | Defined zeroing and verification criteria |
| Reset attempted while running | Damage, hand collision, or unintended state | Interlock misuse test | Inhibit or safely reject reset |
| Calendar interference | Date/day/month disturbance or excess load | Concurrent transition test | Physical and functional isolation |
| Excess energy demand | Timekeeping degradation during chrono use | WP-28 matched-state measurements | Rebalance drive, reduce friction, or revise architecture |
| Wear / contamination | Increasing drag, lost motion or poor reset | Endurance and service inspection | Materials, lubrication and service criteria TBD |

## 8. Open decisions

- Coupling type and location.
- Switching mechanism (column wheel, cam, or other).
- Counter drive and carry architecture.
- Reset hammer, heart-piece, or alternative zeroing method.
- Reset-energy path and return-force strategy.
- Exact 12-hour counter behavior after one full cycle.
- Pusher/control layout and tactile requirements.
- Torque, amplitude, rate, reserve and endurance targets.
- Physical integration with calendar, movement and square package.

## 9. Verification gate

This functional architecture is acceptable for detailed concept work when every required command sequence is defined, all four indications are represented distinctly, calendar isolation is preserved, and each failure mode has a proposed verification method. Passing this document does not approve a physical mechanism, component geometry, packaging, or manufacture.

## 10. Revision history

| Revision | Change |
|---|---|
| 0.1 | Initial functional state, sequence, energy-path and failure-mode definition |
