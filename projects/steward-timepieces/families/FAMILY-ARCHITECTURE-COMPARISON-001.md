# STEWARD FAMILY ARCHITECTURE COMPARISON

**Document ID:** FAC-001  
**Revision:** 0.1  
**Status:** Preliminary comparative architecture record; not a selection or compatibility approval  
**Date:** 2026-11-30  
**Families:** C-01 and CIRC-CHRONO-01  
**Authority:** SHMC-001; SPAS-001

## 1. Purpose

Compare the two family briefs to identify common engineering questions, family-specific requirements, and possible future functional contract candidates. This record does not select a movement, declare modules reusable, establish physical compatibility, or rank one family over the other.

## 2. Side-by-side product architecture

| Dimension | C-01 | CIRC-CHRONO-01 |
|---|---|---|
| Product identity | Automatic mechanical chronograph with calendar | Independent circular mechanical chronograph |
| Case direction | Square | Circular |
| Primary complication | Chronograph | Chronograph |
| Winding | Automatic intent established | Manual/automatic unresolved |
| Time indication | Hours/minutes; separate running seconds | Not yet baselined |
| Chronograph seconds | Central | Central/subdial unresolved |
| Totalizers | 30-minute and 12-hour | Range and arrangement unresolved |
| Calendar | Weekday, date, twelve-position month | Not in baseline; optional only by decision |
| Display studies | D/E/F and calendar A/B candidates | No layout candidates yet |
| Movement strategy | Purpose-built/adapted unresolved | Independent purpose-built/adapted/shared assessment; unresolved |
| Regulation | Candidate comparison exists; no selection | Not yet screened |
| Package envelope | Not frozen | Not defined |
| Performance targets | 4 Hz proposed; 60–70h aspirational; −4/+6s/day proposed | Not defined |
| Architecture maturity | Existing functional baseline and work-package studies | Concept capture only; G0 requirements decision outstanding |

## 3. Common functional concerns — not common physical modules

Both families will need to address the following topics because of their mechanical chronograph identity. The detailed requirements and solutions may differ.

| Concern | Potential common contract subject | Why it may be shared | What must remain family-specific |
|---|---|---|---|
| Chronograph state behavior | Start, stop, reset state semantics and event definitions | Both require a coherent chronograph operating model | Control topology, timing, mechanism geometry, sequencing details |
| Elapsed-time accounting | Defined elapsed-time units and indication behavior | Both need truthful elapsed-time indication | Totalizer range, register layout, resolution |
| Chronograph engagement | Functional engagement/disengagement behavior | Both transmit energy into a chronograph train | Coupling type, torque/load limits, physical interfaces |
| Reset behavior | Reset command, zero-state definition, completion criteria | Both require reliable reset | Hammer/heart geometry, number of hands, reset energy |
| User controls | Command meaning and safe operating states | Both need deliberate user actuation | Pusher count, position, travel, force, sealing |
| Verification records | State coverage, timing, reset, wear and rate-impact evidence format | Common evidence discipline improves traceability | Family-specific test limits and acceptance criteria |
| Service records | Adjustment, inspection and repair documentation | Both require maintainability | Tools, access, disassembly sequence, parts |

These are candidates for P1 functional contracts or P0 documentation conventions only after the actual family requirements are approved. They do not imply a common chronograph module.

## 4. Deliberately independent decisions

The following shall not be inherited across families without a documented decision and evidence:

- Movement outline, diameter, thickness, plate/bridge topology and datum scheme.
- Barrel, mainspring, gear train, wheel counts, tooth forms, ratios, pivots and bearings.
- Winding system, rotor, reversers, winding train and automatic-winding efficiency.
- Escapement, oscillator, balance, hairspring, frequency and regulation system.
- Chronograph coupling, control, column wheel/cam, levers, brake, hammer and reset geometry.
- Hand stack, register placement, dial opening, crystal clearance and axial stack.
- Case controls, pusher axes, crown position, sealing, shock paths and structural supports.
- Calendar mechanism and correction behavior.
- Energy, torque, power, rate, reserve, tolerance and durability limits.
- Manufacturing processes, supplier selection, service tools and acceptance criteria.

## 5. Preliminary interface-candidate register

| Candidate ID | Functional subject | Potential contract level | Current disposition | Evidence required before standardization |
|---|---|---|---|---|
| FC-01 | Chronograph command semantics | P1 candidate | Not defined | Approved command/state model for each family; compare behavior |
| FC-02 | Chronograph state/event vocabulary | P0/P1 candidate | Vocabulary may be documented; semantics unapproved | Controlled state/event dictionary and family mapping |
| FC-03 | Elapsed-time data semantics | P1 candidate | Not defined | Resolution, range, rollover and indication requirements per family |
| FC-04 | Reset completion criteria | P1 candidate | Not defined | Defined zero-state, timing, alignment and failure criteria |
| FC-05 | Verification evidence format | P0 candidate | Program standard may apply | Approved common record schema; no shared physical design implied |
| FC-06 | Service documentation format | P0 candidate | Program standard may apply | Approved document conventions and family-specific procedures |

No P2 physical interface or P3 reusable module is proposed by this comparison.

## 6. Family-specific engineering work remaining

### C-01
- Reconcile the selected dial/display direction with the square package envelope.
- Complete common-envelope geometry and axial clearance inputs.
- Compare chronograph architectures against actual energy, rate, control, service and packaging constraints.
- Resolve calendar event source, month-length behavior, correction safety and mechanism architecture.
- Extend the integrated model and traceability to all required month and display functions.
- Establish family-specific FMEA and quantitative energy/load basis.

### CIRC-CHRONO-01
- Conduct G0 requirements workshop and approve intended use and chronograph specification.
- Decide winding mode and ordinary-time indication.
- Define elapsed-time range, resolution, hand/register strategy and control concept.
- Establish circular case/dial proportions and package requirements independently.
- Develop chronograph and movement architecture alternatives from its own requirements.
- Establish energy, regulation, service, durability and performance targets.

## 7. Comparison method and decision rules

No numerical scoring is performed because the families do not yet share a sufficiently complete, normalized requirements baseline. A future comparison shall:
1. Compare each candidate against its own family requirements first.
2. Use common criteria only where the requirement meaning and verification method genuinely align.
3. Record family-specific weights and rationale rather than imposing a false common score.
4. Separate functional similarity from physical compatibility.
5. Retain alternatives when evidence is insufficient.
6. Require human approval for architecture and interface decisions.

## 8. Conclusions at revision 0.1

1. The shared product-level theme is mechanical chronograph function, not a shared movement.
2. The clearest near-term commonality is documentation and verification discipline.
3. Chronograph state semantics, command behavior, elapsed-time meaning and reset criteria may become common functional contract candidates, but their detailed definitions must be approved independently for each family.
4. No physical interface is ready for P2 classification.
5. No module is ready for R1 or R2 reuse classification.
6. C-01 retains its more mature automatic/calendar requirements; CIRC-CHRONO-01 remains an independent concept requiring G0 definition.

## 9. Revision history

| Revision | Date | Change | Author / approver |
|---|---|---|---|
| 0.1 | 2026-11-30 | Initial two-family comparison and preliminary functional-contract candidates | Prepared for human review; not approved |
