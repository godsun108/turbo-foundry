# STEWARD CIRC-CHRONO-01 — FAMILY ARCHITECTURE BRIEF

**Document ID:** CIRC-CHRONO-01-FAB-001  
**Revision:** 0.1  
**Status:** Concept architecture brief for human review; not a released product specification  
**Family:** Independent circular mechanical chronograph  
**Governing program documents:** SHMC-001; SPAS-001; SPR-001  
**Date:** 2026-11-30

## 1. Identity and intent

CIRC-CHRONO-01 is an independent circular mechanical chronograph family. It is not a circularized C-01, a derivative movement, or a presumed recipient of C-01 modules. Its architecture begins from its own product identity, dial proportions, movement strategy, user interface, and service objectives.

**Primary differentiator:** a mechanically coherent, chronograph-led circular watch whose architecture is composed around the circular dial and case from first principles.

**Initial concept intent**
- Mechanical chronograph as the defining complication.
- Circular external package direction.
- Clear elapsed-time reading and intuitive start/stop/reset interaction.
- A deliberate, balanced relationship between ordinary time indication and chronograph indications.
- Serviceable movement architecture with visible ownership of adjustments and wear parts.
- Preserve freedom to choose a purpose-built movement rather than force compatibility with C-01.

**Not yet established**
- Automatic versus manual winding.
- Central versus subdial chronograph seconds.
- Number, scale, and range of chronograph totalizers.
- Continuous running-seconds indication.
- Calendar or other additional complications.
- Movement topology, coupling, control, reset, escapement, frequency, reserve, rate target, dimensions, and water resistance.

These are intentional open requirements, not omissions to be silently filled by assumptions.

## 2. Requirements baseline

**Requirements document:** None approved at this revision. This brief is the initial concept capture and requires a human G0 requirements decision.

### Proposed concept requirements for review

| ID | Proposed requirement | Status |
|---|---|---|
| CC01-P-001 | Mechanical timekeeping | Concept intent; confirm at G0 |
| CC01-P-002 | Mechanical chronograph | Core family identity; confirm functional scope |
| CC01-P-003 | Circular external case direction | Concept direction; envelope not defined |
| CC01-P-004 | Legible elapsed-time indication | Required design objective; criteria open |
| CC01-P-005 | Start/stop/reset user control | Expected chronograph functions; control layout open |
| CC01-P-006 | Serviceable movement and adjustment access | Program principle; family criteria open |
| CC01-P-007 | Independent architecture assessment | Mandatory; no inherited C-01 geometry or compatibility |

### Questions to resolve before G0

1. Winding: manual, automatic, or both?
2. Chronograph display: central seconds, subdial seconds, or another arrangement?
3. Totalization: minutes only, hours plus minutes, or another duration range?
4. Running seconds: required, optional, or omitted?
5. Calendar: none, date, or broader calendar?
6. Chronograph actuation: two-pusher, monopusher, or alternative?
7. Intended use and wearer: dress, daily, sport, technical, or other?
8. Performance targets, environment, durability, and water resistance?
9. Desired service interval, parts availability, and ownership horizon?

No answer is inferred from C-01.

## 3. Form and package intent

- **Case family:** Circular.
- **External envelope:** Not defined; case diameter, thickness, lug/attachment form and proportions require product decision and controlled design.
- **Movement structural envelope:** Not defined independently of the eventual movement strategy.
- **Dial/crystal opening:** Not defined.
- **Display envelope:** To be composed from the selected chronograph and time indication requirements; no register positions or hand stack are assumed.
- **Axial stack:** Not defined; crystal, hand, dial, movement and caseback clearances require controlled datums.
- **Controls:** Crown and chronograph control count, placement, feel, sealing and actuation forces are open.
- **Structural support:** Mainplate/bridge topology to be designed for the chosen architecture and package.
- **Service paths:** To be defined around the selected chronograph mechanism, regulating system and case opening strategy.

Circular appearance does not require a circular movement plate. The movement may be circular, shaped, integrated, or otherwise purpose-built if supported by a documented rationale. No dimensions are approved by this brief.

## 4. Movement architecture

**Movement strategy:** Unresolved. Purpose-built is a fully valid starting option; shared/adapted architecture may be considered only after requirements and evidence justify it.

**Functional domains to evaluate**
1. Energy storage and winding (winding mode not yet selected).
2. Going train and regulated time base.
3. Motion works and ordinary time indication.
4. Chronograph drive, coupling, control, brake, reset and indication.
5. Optional additional complications, only if approved by requirements.
6. Dial-side indication, hand stack and user interface.
7. Structural support, case interface and service access.

**Architecture alternatives to study**
- Integrated versus modular chronograph architecture.
- Column-wheel versus cam/lever control, where applicable to the selected mechanism.
- Horizontal/lateral versus vertical coupling, or other justified coupling approaches.
- Central versus subdial elapsed-seconds indication.
- Manual versus automatic winding and their effects on thickness, energy, service and display.
- Chronograph totalizer arrangement and reset sequencing.
- Escapement/regulator alternatives assessed on accuracy, energy, shock, serviceability and manufacturability.

These are comparison topics, not selections or claims that all alternatives are equally suitable.

## 5. Module and interface allocation

This initial allocation identifies responsibilities only. It does not establish physical modules, C-01 compatibility, or reuse.

| Domain | Responsibility | Allocation status | Reuse class |
|---|---|---|---|
| Energy | Store and deliver energy | Winding and barrel strategy open | Unassessed |
| Winding | Manual/automatic input and transmission | User requirement unresolved | Unassessed |
| Going train | Supply regulated time base and required indications | Architecture open | Unassessed |
| Regulation | Oscillator and escapement | Alternatives not yet screened | Unassessed |
| Time display | Motion works and ordinary time indication | Display requirements open | Unassessed |
| Chronograph | Drive, coupling, control, brake, reset and elapsed-time indication | Core domain; functional detail open | Unassessed |
| Additional complications | Calendar or other functions | Not in baseline; require explicit addition | Unassessed |
| Structure | Plate, bridges, supports and bearings | Package-led architecture open | Unassessed |
| Case interface | Crown, pushers, seals and package boundary | Circular direction only | Unassessed |

No SPR-001 C-01 module is allocated to this family. Any future candidate reuse must undergo separate R1/R2/R3 assessment with interface and load evidence.

## 6. Energy, loads and risk

No quantitative energy or load budget is possible until winding, chronograph scope, frequency, train architecture and operating states are defined.

The eventual energy model shall separately account for:
- Base timekeeping.
- Chronograph start and reset transients.
- Chronograph running load and totalizer advancement.
- Winding input and losses, for the selected winding system.
- Any additional complication load.
- End-of-reserve behavior and rate stability.

Primary risks include chronograph engagement energy and rate disturbance; control/reset sequencing; coupling wear; hand/register readability; pusher ergonomics and sealing; shock response; movement/case structural support; and service access.

A family-specific FMEA or equivalent risk record is required before G2/G3.

## 7. Manufacturing and service

Manufacturing route, materials, finishes, tolerances, suppliers, inspection methods and costs remain undefined. Architecture selection shall consider available process capability, repairability, adjustment, lubrication, parts replacement, and long-term support.

The service strategy shall explicitly identify chronograph adjustment, reset calibration, regulating-system access, wear components, case opening, and safe user operation. Do not adopt C-01 service assumptions without a family-specific review.

## 8. Verification strategy

| Requirement area | Method | Acceptance criterion | Evidence required |
|---|---|---|---|
| Chronograph function | State/kinematic analysis, then prototype test | Start/stop/reset and elapsed-time indications satisfy approved functional requirements | State model and test records |
| Elapsed-time legibility | Dial layout review and user evaluation | Approved readability criteria under defined viewing conditions | Layout review and usability evidence |
| Rate stability | Analytical load assessment, then instrumented timing test | Family-specific rate target under defined states | Timing records and uncertainty |
| Energy/reserve | Energy budget and measured reserve test | Family-specific reserve requirement | Calculation and test report |
| Package fit | Controlled CAD and tolerance analysis | Clearances, sealing and service paths meet approved limits | Controlled geometry and analysis |
| Durability | Defined shock, wear and endurance tests | Criteria established at requirements baseline | Test procedures and reports |
| Serviceability | Assembly/service trials | Approved service tasks completed using defined tools and procedures | Service records |

No numeric acceptance values are created by this concept brief. Verification stages and evidence types must remain distinct.

## 9. Decisions and review gates

- **G0:** Approve intended wearer/use, chronograph function, winding, indications, environment and performance requirements.
- **G1:** Compare independent movement and chronograph architectures; record alternatives and rationale.
- **G2:** Define and review family-specific functional and physical interfaces.
- **G3:** Establish controlled geometry, loads, energy, tolerances, risk and service definition.
- **G4:** Approve prototype build package, inspection plan, safety review and procurement.
- **G5:** Validate the identified prototype against approved requirements.
- **G6:** Authorize production only after complete technical, quality, service, supply and human review.

No gate is passed. No architecture, supplier, purchase, tooling, manufacture or release is authorized.

## 10. Revision history

| Revision | Date | Change | Author / approver |
|---|---|---|---|
| 0.1 | 2026-11-30 | Initial independent circular chronograph concept brief | Prepared for human review; not approved |
