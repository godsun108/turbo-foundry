# STEWARD C-01 — FAMILY ARCHITECTURE BRIEF

**Document ID:** C01-FAB-001  
**Revision:** 0.1  
**Status:** Proposed architecture baseline for human review; not a released product specification  
**Family:** C-01 square chronograph-first automatic mechanical watch  
**Governing program documents:** SHMC-001; SPAS-001; SPR-001  
**Date:** 2026-11-30

## 1. Identity and intent

C-01 is STEWARD's first integrated proving-ground watch family. Its identity is a chronograph-first automatic mechanical watch in an intended square package. The square package is a product-design objective, not a frozen case or movement geometry.

**Primary differentiator:** a legible, fully integrated mechanical chronograph with calendar information.

**Design intent**
- Chronograph is the primary complication and must remain visually and mechanically prioritized.
- Preserve clear separation between central chronograph seconds and continuous running seconds.
- Provide 30-minute and 12-hour chronograph totalization.
- Provide weekday, day-of-month, and twelve-position month indication; a month-name window is preferred.
- Preserve serviceability, mechanical integrity, readable indications, and honest evidence status.
- Allow a purpose-built movement if the square product envelope or functional integration warrants it.

**Non-goals at this revision**
- No universal movement outline or dimensions.
- No assumption that a square case requires a square mainplate.
- No selected chronograph coupling, control, escapement, calendar mechanism, or display candidate.
- No claim of production readiness, physical fit, measured accuracy, or validated power reserve.

## 2. Requirements baseline

**Source baseline:** C-01 requirements and associated controlled work packages in the repository; current family-level summary is the program README and WP-13/WP-14/WP-20/WP-68 design basis. Detailed requirement IDs and revisions remain authoritative in their source documents.

### Functional baseline

| ID | Requirement / intent | Status |
|---|---|---|
| C01-F-001 | Automatic mechanical winding | Established family intent; detailed winding architecture open |
| C01-F-002 | Hours and minutes | Required |
| C01-F-003 | Central chronograph seconds | Required |
| C01-F-004 | Separate continuous running seconds | Required |
| C01-F-005 | 30-minute chronograph totalizer | Required |
| C01-F-006 | 12-hour chronograph totalizer | Required |
| C01-F-007 | Weekday indication | Required |
| C01-F-008 | Day-of-month indication | Required |
| C01-F-009 | Twelve-position month indication | Required; month-name window preferred |
| C01-F-010 | Chronograph-first hierarchy | Primary product requirement |
| C01-F-011 | Square external package direction | Active design objective; envelope not frozen |

### Performance targets and evidence status

| Parameter | Current planning value | Evidence status |
|---|---:|---|
| Oscillator frequency | 4 Hz / 28,800 vph | Proposed target; not verified |
| Power reserve | 60–70 hours | Aspirational; energy/barrel feasibility not demonstrated |
| Rate | −4/+6 seconds per day | Proposed goal; test protocol and physical evidence required |

These values are not measured results or production acceptance specifications. Any later acceptance baseline shall define conditions, measurement method, sample/configuration, uncertainty, and decision authority.

### Calendar truth requirements

The month display shall represent the actual month state. The mechanism must explicitly define how month transitions are initiated and how differing month lengths, February, leap years (if supported), and user correction are handled. A twelve-position indicator alone does not constitute an annual or perpetual calendar. Do not assume a 31-day rollover or a leap-year mechanism.

## 3. Form and package intent

- **Case family:** Square direction.
- **External envelope:** Not defined; controlled industrial design and case envelope required.
- **Movement structural envelope:** Not defined; must be derived from architecture and package requirements.
- **Dial/crystal opening:** Not defined.
- **Display envelope:** Includes central hands, separate running-seconds indication, two chronograph totalizers, weekday/date/month indications.
- **Axial stack:** Not defined; datum strategy and full hand/register/calendar Z-clearance study required.
- **Controls:** Crown and chronograph actuation strategy not selected; access, sealing, ergonomics, and correction safety require study.
- **Structural support:** Mainplate/bridge topology unresolved.
- **Service paths:** Must permit adjustment and repair of chronograph and calendar without unacceptable disturbance to the regulating system.

The common-envelope candidates D/E/F and calendar candidates A/B remain comparative candidates. No candidate is selected. No physical fit is claimed.

## 4. Movement architecture

**Movement strategy:** Purpose-built versus adapted/shared architecture unresolved. The product requirements may justify a bespoke integrated movement; no reuse class is assigned at this stage.

**Functional architecture domains**
1. Automatic and manual winding / energy storage.
2. Going train and regulated time base.
3. Motion works and ordinary time indication.
4. Chronograph drive, coupling, control, brake, reset, and totalizers.
5. Calendar drive, weekday/date/month state and indication.
6. Display/hand stack and dial-side integration.
7. Structural support, case controls, and service access.

**Open architecture alternatives**
- Chronograph coupling and control architecture: not selected.
- Chronograph totalizer drive and reset sequencing: not selected.
- Escapement/regulator: Swiss lever reference, Co-Axial-family challenger, and detent comparator remain study alternatives; no selection.
- Calendar: manual month correction reference, annual-calendar development challenger, and bounded perpetual-calendar feasibility remain distinct options; no selection.
- Display: D/E/F layout candidates remain unselected; calendar A/B comparisons remain unselected.
- Automatic winding: rotor/reverser/barrel implementation not dimensioned or qualified.

## 5. Module and interface allocation

This is a functional allocation, not a physical module definition. Registry module IDs are planning references only.

| Domain | Responsibility | Current allocation | Reuse class | Status |
|---|---|---|---|---|
| Energy | Store and deliver energy | Barrel and energy path | Unassessed | Functional only |
| Winding | Automatic and manual winding | Rotor/reverser concept | Unassessed | Functional only |
| Going train | Transmit energy to regulated time base and displays | Train architecture open | Unassessed | Functional only |
| Regulation | Oscillator and escapement | Candidate comparison | Unassessed | Unselected |
| Time display | Motion works, hours/minutes, running seconds | Functional requirement defined | Unassessed | Functional only |
| Chronograph | Drive, coupling, controls, brake, reset, seconds and totalizers | Primary complication domain | Unassessed | Unselected |
| Calendar | Weekday/date/month state, drive and indications | Requirements defined; mechanism open | Unassessed | Unselected |
| Calendar control | User correction and safety | Control behavior open | Unassessed | Functional only |
| Structure | Mainplate, bridges, bearings and support | Architecture open | Unassessed | Not physically defined |
| Case interface | External controls and package boundary | Square direction | Unassessed | Not physically defined |

No C-01 module is qualified for reuse in another family by this brief.

## 6. Energy, loads and risk

The energy budget must account for base timekeeping, automatic winding losses, chronograph running and switching states, calendar actuation, hand/register friction, lubrication, and end-of-reserve behavior. No numerical torque, power, efficiency, or reserve calculation is approved by this brief.

Required state cases include:
- Base timekeeping with chronograph stopped.
- Chronograph start, stop, and reset transitions.
- Chronograph running with both totalizers advancing.
- Calendar transition coincident with chronograph operation.
- Manual winding and automatic winding input.
- Calendar correction and any prohibited correction windows.
- Low-energy/end-of-reserve operating conditions.

Primary risks: chronograph load causing rate disturbance; calendar transition energy demand; hand/register interference; correction-induced damage; automatic winding efficiency; shock-induced engagement/reset errors; inaccessible service adjustments; and square-package display/structural conflicts.

A family-specific FMEA or equivalent risk record is required before G2/G3 decisions.

## 7. Manufacturing and service

Candidate manufacturing routes remain open. Architecture shall support controlled plate/bridge manufacture, wheel and pinion production, pivots/bearings, springs, jewels, finishing, lubrication, assembly and adjustment. Supplier capability and cost are unknown.

Service requirements:
- Document chronograph adjustment and reset procedures.
- Define safe calendar correction and setting instructions.
- Provide access to regulation and critical adjustments.
- Identify wear parts, lubrication points, tools, and replacement strategy.
- Preserve a repairable architecture over the intended ownership lifecycle.

No supplier, process, tolerance, material, finish, or tooling is approved by this brief.

## 8. Verification strategy

| Requirement area | Method | Acceptance basis | Evidence needed |
|---|---|---|---|
| Functional indication | State/kinematic analysis, then prototype test | Every required indication correct in all defined states | State tables, test records |
| Chronograph | Functional analysis, then instrumented prototype test | Start/stop/reset, elapsed-time indication and totalizer behavior meet controlled requirements | Timing and reset records |
| Calendar | Calendar state analysis, then cycle/correction tests | Correct weekday/date/month behavior across specified month lengths and correction cases | Transition matrix and test logs |
| Rate stability | Analytical load estimate, then timing measurements | Approved rate target under defined operating states | Timing traces and uncertainty |
| Power reserve | Energy model, then measured reserve test | Approved reserve requirement under defined winding/full-wind conditions | Energy budget and reserve test |
| Package fit | Controlled CAD and tolerance analysis | All required clearances and service paths satisfy approved limits | Released geometry and analysis |
| Durability/service | Defined endurance, shock and service tests | Criteria to be established from product requirements | Test procedures and reports |

Analysis, geometry, prototype verification, validation, and production evidence shall remain separate. Passing software tests does not establish physical performance.

## 9. Decisions and review gates

- **G0:** Family intent and requirements baseline require human approval.
- **G1:** Select functional architecture only after candidate comparison and risk review.
- **G2:** Approve interfaces only when functional and physical definitions are complete to their intended class.
- **G3:** Require controlled geometry, load/energy calculations, tolerance analysis, and risk closure.
- **G4:** Require build package, inspection plan, safety review, and explicit procurement approval.
- **G5:** Require prototype evidence against approved acceptance criteria.
- **G6:** Require complete production, quality, service, supplier, and human release approvals.

No gate is passed by this brief. No design, procurement, tooling, manufacture, or production release is authorized.

## 10. Revision history

| Revision | Date | Change | Author / approver |
|---|---|---|---|
| 0.1 | 2026-11-30 | Initial family architecture brief; functional baseline and unresolved decisions consolidated | Prepared for human review; not approved |
