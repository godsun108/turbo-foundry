# STEWARD C-01 — WP-68 Common-Envelope Dial-Side and Movement Integration Study

**Document ID:** C01-WP-68  
**Revision:** 0.6  
**Status:** Historical concept study; month-related display and CAD content superseded by WP-78  
**Date:** 2026-11-29  
**Applies to:** C-01 integrated movement, dial-side display, square-package study  
**Predecessors:** WP-11, WP-12, WP-13, WP-14 (movement architecture), WP-19, WP-20, WP-21, WP-SQ-01, WP-SQ-02, WP-25, WP-28, WP-13 month-indication basis, WP-14 calendar trade study  
**Related source studies:** `dial-side-display-arrangement-study-01.md`, `mechanical-layout-and-packaging-study-01.md`

> **WP-78 scope control (2026-12-08):** C-01 has no month window or month indication. All month-related display reservations, calendar candidate overlays, month correction interfaces, month-related scoring criteria, and month geometry assumptions in this historical study are superseded and are not valid C-01 CAD inputs. The active C-01 display baseline is weekday/date only. Retain this document's non-month chronograph and package concepts as historical study material; use the WP-78 weekday/date-only register and tests for current C-01 handoff. Month indication remains separate under LUNAR.

## 1. Purpose and authority

This work package reconciles the existing C-01 dial-side display studies, chronograph spatial architecture, integrated functional layout, square-package topology, and newly added month indication into one common-envelope comparison.

It is an integration study, not a new independent movement architecture. Existing controlled work packages remain the authorities for their subsystem calculations and definitions. WP-68 owns the cross-subsystem display/layout reconciliation and records the requirements that must be represented together before any geometry is frozen.

**Scope clarification:** C-01's integrated display scope for this study includes hours/minutes, running seconds, central chronograph seconds, 30-minute and 12-hour chronograph totalizers, weekday, day-of-month, and a twelve-position month indication with a preferred month-name window. This supersedes earlier WP-13 and WP-20 statements that treated the month window as excluded or a separate scope decision. The month mechanism itself remains governed by the month-indication basis and WP-14 calendar trade study. This scope addition does not silently add moon phase, planetary indications, leap-year logic, or a perpetual calendar.

## 2. Design priorities and non-negotiable constraints

1. Chronograph function remains the primary complication and must not be displaced by calendar packaging.
2. The central chronograph seconds indication is distinct from continuous running seconds.
3. The 30-minute and 12-hour chronograph counters remain separate functional indications.
4. Weekday, date (1–31), and month must be independently legible and serviceable.
5. The square C-01 concept remains an active packaging objective; a circular timekeeping core within a rounded-square plate/bridge perimeter remains a study configuration, not a frozen architecture.
6. Circular wheels, barrels, balance and rotor may remain circular inside a square structural/package concept where appropriate.
7. Calendar correction must not create an unsafe engagement with the date/month drive or interfere with chronograph controls.
8. Bridge, plate, dial, hand, rotor and case interfaces must be evaluated as a single axial/radial envelope.
9. No dimensions, coordinates in millimetres, tooth counts, forces, torque, energy, tolerances, or physical fit claims may be invented to complete a drawing.

## 3. Coordinate and envelope convention

Retain the established dial-side coordinate convention:
- Origin O: nominal movement/dial center.
- +X: 3 o'clock; +Y: 12 o'clock.
- Dial-side orthographic view from crystal toward movement.
- Use normalized x/R and y/R for visual comparison only.
- Convert to millimetres only after a controlled dial-opening radius and datum are approved.
- Z must reference one future controlled axial datum; its identity and location remain TBD.

A common-envelope comparison must use the same future inputs for every candidate:
- dial opening and visible crystal aperture;
- square plate/case perimeter and corner radii;
- movement radial and axial limits;
- dial plane and crystal underside;
- hand-stack and sweep envelopes;
- register/window aperture and legibility requirements;
- calendar disc/ring swept envelopes;
- rotor sweep and caseback clearance;
- stem, crown, pusher and corrector axes;
- bridge removal direction, screw access and tool/service paths.

Until those inputs exist, candidates are normalized concept overlays only. The ETA 7750 and SW500 reference dimensions cited in earlier studies remain comparators and must not be used as C-01 targets.

## 4. Required display inventory

| ID | Indication | Functional location/interface | Primary constraints |
|---|---|---|---|
| DISP-01 | Hours and minutes | Central coaxial hand stack | Highest everyday readability; crystal and hand clearance |
| DISP-02 | Central chronograph seconds | Central axis, separate hand | Chronograph visibility, hand-stack height, zero alignment |
| DISP-03 | 30-minute chronograph totalizer | Candidate register axis | Counter ratio, hand/scale clearance, drive/reset |
| DISP-04 | 12-hour chronograph totalizer | Candidate register axis | Counter ratio, hand/scale clearance, drive/reset |
| DISP-05 | Continuous running seconds | Separate register or approved alternative | Must not be confused with chrono seconds |
| DISP-06 | Weekday | Dedicated aperture/window | Disc/indexing, legibility, correction access |
| DISP-07 | Day-of-month 1–31 | Dedicated aperture/window | Date indexing, month-end behavior, correction safety |
| DISP-08 | Month (12 states) | Preferred month-name window | Month actuator/program choice, indexing, correction, disc/ring clearance |

All display axes and apertures remain provisional until reconciled with movement-side drives and actual component geometry.

## 5. Candidate dial-side arrangements for common-envelope study

### Candidate D — inherited square-display topology with month zone reserved

Carry forward the WP-SQ-02 study arrangement:
- central hour/minute and central chronograph seconds;
- upper-left 30-minute counter;
- lower-right 12-hour counter;
- lower-left running seconds;
- upper-right paired weekday/date display.

Add a **reserved month-indication zone** along the upper dial perimeter, provisionally centered toward 12 o'clock, as a separate month-name window. The zone is a reservation only; it is not a selected aperture coordinate or proof that the month disc/ring fits.

**Main risk:** the upper-left 30-minute register and upper-right weekday/date cluster already consume upper dial area. The month window may reduce marker space or force smaller apertures/registers. This candidate must be tested for readability and physical clearance before any preference is recorded.

### Candidate E — upper calendar band

Retain the WP-SQ-02 chronograph register locations and reserve a common upper band for weekday, date and month indications. Compare:
- three adjacent apertures;
- a paired weekday/date aperture plus separate month-name window;
- one calendar frame with internal separators.

This is a dial-side presentation family only. It does not imply a common calendar disc or shared actuator.

**Main risk:** aperture crowding and reduced 12-o'clock marker/scale space. The band must be checked against the upper-left chronograph register and its hand/scale envelope.

### Candidate F — split calendar perimeter

Retain the chronograph register positions and evaluate weekday/date as a paired cluster in the upper-right zone, with the month-name window in a different perimeter zone selected only after the actual dial/case envelope and correction controls are known.

Potential locations to compare are the upper-center, lower-center, or a peripheral arc. No location is preferred in advance.

**Main risk:** a visually balanced dial may create a long calendar transmission path, difficult correction access, or extra bridge/removal complexity. A display location does not determine where its drive mechanism must sit.

## 6. Calendar mechanism configurations to overlay

Use WP-14's current allocation:
- **Calendar Candidate A:** twelve-position month indicator with manual monthly correction; low-complexity reference.
- **Calendar Candidate B:** annual-calendar program controlling month lengths/month advance; preferred development challenger, not selected.
- **Calendar Candidate C:** perpetual-calendar feasibility only; bounded, not a baseline.

For every dial candidate D/E/F, compare at least A and B in the same envelope. Candidate C is a separate feasibility overlay only if it can be done without diverting the chronograph integration gate.

A generic 31-day date wheel is not a month-boundary source. Month advancement must be driven by an explicitly defined event or user correction. No month cam profile, tooth count, indexing force, or calendar program geometry is specified here.

## 7. Integrated functional and physical interface register

| Interface | From → To | Required closure evidence |
|---|---|---|
| IF-11 | Going train → calendar/day advance | Named take-off, ratio, phase, event timing and measured load |
| IF-12 | Calendar drive → weekday/date | Indexing sequence, jumper behavior, correction safety and endurance |
| IF-13 | Month actuator/program → month display | Defined month-boundary source, twelve-state sequence, correction interlock |
| IF-14 | Calendar works → dial apertures | Disc/ring envelope, aperture drawing, legibility and dial clearance |
| IF-15 | Chronograph train/control → three chrono indications | Source speed, ratios, coupling, brake, reset, zero alignment and load evidence |
| IF-16 | Chronograph → central hand stack | Coaxial axis, hand height, sweep, interference and reset repeatability |
| IF-17 | Motion works → hour/minute stack | Datum, hand heights, setting and clearance |
| IF-18 | Main plate/bridges → calendar and chrono works | Bearing support, stiffness, screw/tool access, assembly/removal sequence |
| IF-19 | Stem/pushers/correctors → controls | Axis, travel, force, sealing, safe sequencing and misuse tests |
| IF-20 | Rotor/barrel/going train → combined functions | Rotor sweep, torque margin, chronograph-running and calendar-changeover energy evidence |

These are interface obligations, not evidence that the physical interfaces are already designed.

## 8. Axial stack and structural zoning

The common-envelope model must account for the following functional layers without assuming their thickness or order beyond the current hypothesis:

1. Crystal, bezel and gasket boundary.
2. Main time and chronograph hand stack.
3. Dial, apertures, scales and calendar display surfaces.
4. Dial-side calendar, motion works and any dial-side chronograph elements.
5. Main plate and bridge-supported bearing system.
6. Movement-side chronograph, going train, barrel and regulation.
7. Automatic rotor swept volume.
8. Caseback, supports and casing interfaces.

For each component, the future register must record:
- unique component ID and revision;
- XY center and full envelope/profile;
- Z minimum/maximum and datum;
- swept envelope where it moves;
- evidence source (controlled CAD, supplier drawing, or calibrated measurement);
- tolerance, mating interfaces and required clearance;
- bridge/plate support and removal direction;
- tool access and service sequence.

A static center-point layout is insufficient for a rotor, lever, hammer, clutch, balance, calendar jumper, or any moving hand/disc.

## 9. Comparison method and decision gates

Evaluate each combination D/E/F × Calendar A/B against one common input set. Record a result as **not evaluable** when the necessary geometry or evidence is absent; do not convert missing data into a pass.

| Criterion | Required evidence |
|---|---|
| Chronograph priority/readability | Legibility review and counter/hand-scale separation |
| Everyday time readability | Hand/marker visibility and normal viewing assessment |
| Weekday/date/month readability | Aperture dimensions, character size, viewing and indexing |
| Radial fit | Full component/profile and case/dial envelope comparison |
| Axial fit | Datum-controlled Z stack and swept envelopes |
| Calendar correctness | Month-boundary event model, 12-state transition and correction tests |
| Chronograph correctness | Counter kinematics, start/stop/reset and zero alignment |
| Energy/timekeeping | WP-28 measured loads; matched chrono/calendar operating states |
| Structural integrity | Plate/bridge support, deflection and bearing alignment |
| Serviceability | Access, tool paths, module removal and correction-system service |
| Square-package coherence | Rounded-square perimeter, corner zones and casing interfaces |

No weighted numerical score is assigned in Rev 0.1 because the physical envelope and aperture requirements are not controlled. A numeric matrix now would create false precision.

### Gate 1 — concept comparison
All D/E/F × A/B candidates shown in one normalized dial envelope; conflicts and unknowns logged.

### Gate 2 — controlled geometry
Approved case/dial envelope, axial datum, display dimensions and component source geometry available.

### Gate 3 — integrated CAD and analysis
Complete dial/movement assembly, swept-motion and tolerance-aware clearance checks, service sequence and bridge access review.

### Gate 4 — prototype verification
Physical fit gauges/prototype, chrono/calendar concurrent operation, correction misuse, energy/rate, shock and endurance tests.

No gate is passed by a rendered concept sheet alone.

## 10. Six-combination evidence-gated comparison matrix

The executable model now expands the comparison into exactly six combinations:

| Combination | Dial/display candidate | Calendar architecture |
|---|---|---|
| D-A | D — inherited square topology with month zone reserved | A — manual monthly correction reference |
| D-B | D — inherited square topology with month zone reserved | B — annual-calendar development challenger |
| E-A | E — upper calendar band | A — manual monthly correction reference |
| E-B | E — upper calendar band | B — annual-calendar development challenger |
| F-A | F — split calendar perimeter | A — manual monthly correction reference |
| F-B | F — split calendar perimeter | B — annual-calendar development challenger |

Every combination carries the same ten criteria:

1. Chronograph priority, readability and hand/register separation.
2. Weekday, date and month legibility.
3. Radial envelope clearance.
4. Axial stack and Z clearance.
5. Calendar event correctness and month-boundary source.
6. Correction safety and control access.
7. Energy and timekeeping impact.
8. Structural support and bridge access.
9. Serviceability and assembly sequence.
10. Square-package fit and coherence.

The executable record identifies each criterion as **not evaluable**, with result and evidence reference unset. Each combination is marked `not_evaluable_without_controlled_envelope`; all remain `candidate_not_selected`. The model intentionally contains no score, rank, winner, or implicit preference. A blank result is not a pass.

The common evidence inputs are identical for all six combinations: approved dial and crystal opening, controlled square perimeter/corner geometry, radial and axial limits with a named Z datum, hand/register/window/calendar swept envelopes, control axes and service paths, and source-controlled component profiles with tolerance data.

### Required comparison decision record

When the controlled envelope becomes available, each criterion shall record:
- evidence reference and revision;
- method and responsible reviewer;
- result as pass, fail, conditional, or not evaluable;
- risk and required corrective action;
- effect on chronograph priority and serviceability.

Only after all six candidates have been assessed against the same input revision may a comparative recommendation be prepared. Weighted scoring, if later justified, requires an approved weighting rationale and sensitivity review; it must not conceal a failed mandatory requirement.

## 11. Executable functional-register integration

WP-20's `tools/c01_integrated_layout.py` now includes three explicit month-related functional roles:
- `month_indexing` — twelve-state indexing mechanism; physical event source remains unresolved.
- `month_display` — month disc/ring and month-name window.
- `month_corrector` — independent correction control and safe-state interface.

The functional graph now distinguishes a candidate event from calendar drive to month indexing, month indexing to display indication, external correction input, and correction command. The model also publishes a DISP-01 through DISP-08 display inventory, encodes the D/E/F common-envelope dial candidates, and records Calendar A/B/C work allocation and selection status. A qualitative normalized-zone map assigns each required indication to D/E/F display zones without introducing millimetre coordinates. No physical positions or dimensions are assigned. The model deliberately does not choose whether the month-boundary event comes from an annual program or manual monthly operation.

The integrated-layout unit suite now checks the eight display requirements, month component roles, all four month-related interfaces, and coverage of the eight required display roles in each normalized D/E/F zone map. Foundry CI is configured to run this suite alongside the calendar regression suites. Test execution outcome is tracked by the CI run for the resulting branch commit.

## 12. Acceptance criteria for this study

- WP68-AC-01: every required indication DISP-01 through DISP-08 is present in the common display inventory.
- WP68-AC-02: chronograph remains the primary complication and central chronograph seconds is not conflated with running seconds.
- WP68-AC-03: D/E/F and Calendar A/B are explicitly compared without silently selecting an architecture.
- WP68-AC-04: all candidates use the same coordinate convention and future envelope input set.
- WP68-AC-05: all missing physical inputs are identified as TBD/not evaluable.
- WP68-AC-06: month-boundary source is explicit and is not inferred from a 31-day date wheel.
- WP68-AC-07: axial, radial, swept-motion, bridge and service interfaces are included in the comparison plan.
- WP68-AC-08: no physical fit, energy, accuracy, durability or manufacturability claim is made without evidence.

## 13. Open engineering inputs

1. Approved case and dial-opening envelope, including square corner geometry.
2. Dial plane, crystal underside and axial datum.
3. Register and window aperture sizes, scales, typography and legibility criteria.
4. Actual weekday/date/month disc or ring geometry and correction controls.
5. Chronograph source arbor, drive ratios, clutch/control selection and counter geometry.
6. Main plate, bridge, bearing, screw and service-removal geometry.
7. Rotor sweep, barrel/going-train component geometry and caseback clearance.
8. Tolerance classes, inspection method and prototype measurement plan.
9. Month-boundary event source and correction policy selected from WP-14 candidates.

## 14. Revision history

| Revision | Date | Change |
|---|---|---|
| 0.1 | 2026-11-29 | Initial common-envelope reconciliation; adds month indication to integrated display scope and defines D/E/F × Calendar A/B comparison |
| 0.2 | 2026-11-29 | Integrates month indexing, display and correction roles into WP-20 executable register and adds display/interface regression coverage |
| 0.3 | 2026-11-29 | Encodes D/E/F dial candidates and Calendar A/B/C roles in the executable baseline with unselected status |
| 0.4 | 2026-11-29 | Adds normalized D/E/F indication-zone matrix and regression coverage; no physical coordinates assigned |
| 0.5 | 2026-11-29 | Adds executable six-combination D/E/F × Calendar A/B matrix with ten evidence criteria; no scores or selections |

---
**Engineering integrity statement:** WP-68 is a controlled integration study. It is not a dimensioned drawing, parametric CAD assembly, selected architecture, physical-fit certification, prototype, or manufacturing release.
