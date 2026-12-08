# C-01M — Month Module Packaging and Energy Interface Assessment

**Document ID:** C01M-WP-02  
**Revision:** 0.1  
**Status:** Preliminary interface assessment; no geometry or mechanism approved  
**Date:** 2026-12-08  
**Parent:** C01M-WP-01 / PR #59  
**Applies to:** STEWARD C-01M only

## 1. Purpose

Assess the packaging and energy implications of adding a functional month window to the C-01 chronograph-family concept. This is a variant-specific assessment. It does not amend the C-01 weekday/date-only baseline, WP-78, or WP-79.

This work package uses existing C-01 studies as reference evidence for subsystem interfaces and known unknowns. Historical month-window concepts in WP-68 are treated as candidate ideas only; their month-related requirements and overlays were explicitly superseded for C-01 and are not valid C-01 inputs. C-01M independently re-evaluates any reused concept.

## 2. Controlled reference evidence

- mechanical-layout-and-packaging-study-01.md: the movement envelope is open; case, dial, hand-stack, rotor, stem/pusher, service and calendar clearances must be controlled before dimensional CAD.
- wp-68-common-envelope-dial-side-and-movement-integration.md: records historical D/E/F dial-side presentation families and the need to compare aperture legibility, counter crowding, calendar disc sweep, rotor clearance, controls and service paths. Its C-01 month scope is superseded; only its general layout questions and historical visual concepts may be reconsidered for C-01M.
- tools/c01_energy_budget.py: energy estimates require measured barrel torque/angle data and verified stage efficiencies. No generic assumed energy allowance is accepted.
- tools/c01_calendar_model.py and WP-79: C-01 weekday/date logical behavior is independent of a month mechanism. C-01M must not change the C-01 implementation or its contract.
- Chronograph functional architecture and power-distribution work packages: chronograph load and timekeeping disturbance require measured subsystem evidence; calendar integration cannot be declared harmless by inspection alone.

No existing source establishes a dimensioned free volume, a spare torque margin, or a validated month-module attachment point for C-01M.

## 3. Month-module operating modes and energy consequence

### M1 — Independently corrected twelve-state month indicator

The month indicator is manually advanced or reversed by a deliberate correction action. It is not driven by the daily date changeover and does not automatically advance at month end.

**Energy implication:** no recurring daily or monthly going-train take-off is required by the logical contract. The correction event is wearer-powered through a control interface, but the mechanism still requires a stable indexed display. Its retention element, bearing/contact surfaces, and any coupled setting train may impose static friction, disturbance sensitivity, wear, or packaging costs. Those effects must be measured on a physical module. It is therefore incorrect to describe M1 as having zero mechanical cost or zero movement interaction.

**Integration implication:** M1 is the cleanest candidate for isolating month state from the existing weekday/date drive. Its corrector must not back-drive or disturb weekday/date or chronograph mechanisms.

### M2 — Month step coupled to deliberate month-end setting

A deliberate month-end setting action advances the month wheel as well as correcting the date. Ordinary date correction must not advance the month.

**Energy implication:** the month-step event is manually powered if the control is fully wearer-driven. However, the coupled setting train may require additional actuation force, engagement parts and control travel. These must be measured; no force estimate is available.

**Integration implication:** introduces a synchronization and discrimination problem. A normal date correction must be distinguishable from a month-end action. Missed or double month steps need a defined recovery procedure.

### M3 — Annual program

An annual calendar program automatically advances the month state and may encode different month lengths.

**Energy implication:** adds periodic drive load, program indexing and potentially a larger number of calendar contacts. Its actual load and timekeeping effect require torque/energy measurement and instrumented testing.

**Integration implication:** needs an explicit month-length program and leap-year policy if February is automatically handled. It is not a simple month-window addition and should remain outside the initial C-01M baseline unless the product goal is deliberately expanded.

## 4. Packaging interfaces and unresolved envelope

The C-01M assembly must be checked against one common controlled envelope, including:
- case internal perimeter and corner geometry;
- dial opening, crystal aperture and dial plane;
- movement radial and axial limits;
- hours/minutes and central chronograph hand stack;
- running-seconds, 30-minute and 12-hour counter axes, scales and hand sweeps;
- weekday/date display elements and their indexing/retention parts;
- month indicator, retention and correction interfaces;
- rotor sweep, automatic winding works and caseback clearance;
- stem, crown, pusher and corrector axes;
- bridge, plate, screw, tool and service-removal paths.

The movement center, coordinate convention and normalized dial overlays may be reused as a study convention, but no millimetre conversion is permitted until a controlled case/dial datum and actual envelope are approved.

## 5. Dial-side presentation families to re-evaluate

These are presentation candidates only. A window location does not determine the physical location of its mechanism.

### D — Separate month aperture near the upper perimeter

Retain the established chronograph-register concept and paired weekday/date cluster, then evaluate a dedicated month-name window near the upper dial perimeter.

**Potential benefit:** visually clear separation of month from date and weekday.

**Primary risk:** upper-zone crowding near the 30-minute register and weekday/date aperture; potential reduction in counter scale or hour-marker space.

### E — Shared upper calendar band

Present weekday, date and month as a coordinated upper band, either as three apertures or a paired weekday/date display plus a separate month aperture.

**Potential benefit:** coherent calendar grouping and short visual scan.

**Primary risk:** aperture width, text legibility, counter clearance and loss of dial hierarchy. The visual band does not imply a shared disc or shared drive.

### F — Split calendar perimeter

Keep weekday/date together and place the month aperture at a separate perimeter location selected after dial and control packaging are reviewed.

**Potential benefit:** potentially less crowding in the upper register zone.

**Primary risk:** visually unbalanced layout, long or awkward setting/control path, and added service complexity if display placement constrains mechanism routing.

No candidate is selected. The next dial study should compare D/E/F using the same chronograph and case envelope, consistent text scale, identical display-state assumptions and explicit corrector/access overlays.

## 6. Energy and disturbance verification plan

No numerical energy budget is available for the month module. Closure requires:

1. Measure the month module's correction force/torque across all twelve states.
2. Measure retention force and state stability under representative shock/vibration and handling.
3. Measure any parasitic drag if the chosen architecture has a continuously contacting or driven interface.
4. Compare barrel torque and balance amplitude with the module absent and installed.
5. Measure reserve and rate with chronograph stopped and running, and with calendar changeover active.
6. Test month correction at every indexed state and at the December-to-January wrap.
7. Verify that month correction does not disturb weekday/date, chronograph zero, counter alignment or time setting.
8. For M2/M3 only, measure the additional coupled/automatic indexing event and verify no missed or duplicate advance.

Test conditions, acceptance thresholds and instrument uncertainty must be specified before physical testing. Software state tests alone cannot close energy, friction, retention or safety claims.

## 7. Comparative assessment

| Attribute | M1 independent manual | M2 coupled month-end setting | M3 annual program |
|---|---|---|---|
| Automatic going-train month take-off | Not required by contract | Not required if fully wearer-powered | Required |
| Extra monthly wearer action | Yes | Coordinated setting action | No routine month step |
| Extra actuation complexity | Dedicated corrector | Coupled/discriminating control | Program and indexing train |
| Month-length logic | None | None in baseline | Required |
| Calendar coupling | Lowest | Medium | Highest |
| Energy evidence burden | Retention/drag and correction | Retention plus coupled actuation | Program drive, indexing and calendar loads |
| Initial C-01M suitability | Reference baseline | Challenger | Deferred advanced tier |

This is a qualitative engineering comparison, not a measured performance ranking.

## 8. Preliminary disposition

M1 remains the reference candidate for first C-01M prototype planning because it can provide a real twelve-state month window without requiring a daily/monthly going-train drive or annual month-length program. This is a study priority, not final mechanism approval.

Before M1 can be selected, the team must define:
- exact month correction control and user sequence;
- month wheel/disc or equivalent state carrier;
- retention/indexing principle;
- display typography and aperture legibility;
- correction safety and service access;
- physical module tests for force, retention, disturbance, wear and interaction.

## 9. Release boundary

No dimensions, ratios, tooth counts, forces, torque values, material choices, tolerances, gear geometry, CAD solids, or physical fit claims are authorized by this assessment. No change to C-01 is authorized. No procurement, fabrication, merge or deployment is authorized.

**Current disposition:** M1 is the preferred investigation baseline only. D/E/F remain open dial presentation families. Physical packaging and energy feasibility remain unproven.