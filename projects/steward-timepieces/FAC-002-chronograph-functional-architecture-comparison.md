# FAC-002 — Chronograph Functional Architecture Comparison

- **Document ID:** FAC-002
- **Revision:** 0.1
- **Status:** Draft comparison; no common mechanical interface approved
- **Families:** C-01 square automatic chronograph; CIRC-CHRONO-01 independent circular chronograph
- **Inputs:** C01-CFA-001 Rev 0.1; CIRC-CFA-001 Rev 0.1; FAC-001; SPR-001

## 1. Purpose

Compare the two families at the functional level before physical mechanism design. The comparison distinguishes generic chronograph concepts from family-specific requirements. Similar vocabulary does not establish identical behavior, loads, interfaces, geometry, or component compatibility.

## 2. Functional comparison

| Topic | C-01 | CIRC-CHRONO-01 | Comparison disposition |
|---|---|---|---|
| Product identity | Chronograph-first square automatic watch | Independent circular chronograph concept | Distinct family identities |
| Central chrono seconds | Required | Open | C-01-specific until decided |
| Running seconds | Separate, required | Open | No shared display assumption |
| Minute totalizer | 30-minute | Open | No common range assumed |
| Hour totalizer | 12-hour | Open | No common range assumed |
| Start / stop / restart | Required | To be specified | Candidate common command vocabulary only |
| Reset | Stopped-state reset to zero | To be specified | Behavior may differ |
| Split / lap | Not currently required | Open | No common requirement |
| Flyback | Not currently required | Open | No common requirement |
| Winding | Automatic baseline; manual winding desired | Open | Explicitly independent |
| Energy source/path | Candidate barrel-to-going-train-to-chrono take-off | Placeholder pending requirements | Compare only after quantified load models |
| Calendar interaction | Must not disturb weekday/date/month | No calendar inherited | C-01-specific isolation requirement |
| Package/display | Square family architecture | Circular family architecture | Independently engineered |

## 3. Candidate common functional vocabulary

The following terms may form a documentation-level vocabulary if each family adopts compatible definitions:
- start: command to begin or resume elapsed-time measurement;
- stop: command to arrest measurement while retaining the accumulated value;
- reset: command to return stopped elapsed-time indications to their defined origin;
- running: state in which elapsed-time measurement advances;
- stopped/held: state in which the accumulated value is retained.

This vocabulary is not yet a common functional contract. In particular, restart semantics, repeated-command handling, reset interlocks, split/flyback behavior, totalizer carry rules, and indication semantics must be compared after CIRC-CHRONO-01 requirements are approved.

## 4. Candidate interface boundary

A future P0 documentation contract could define command names, state names, event definitions, and verification terminology. A P1 functional contract could additionally define observable command/response behavior and timing tolerances.

No P2 physical interface or P3 mechanical interface is justified by the present evidence. No shared clutch, switching system, reset system, counter train, shaft, arbor, mounting feature, or module is approved. SPR-001 compatibility and reuse classifications must remain unassessed until controlled evidence exists.

## 5. Energy-path comparison

Both families will require an energy budget covering base timekeeping and any active chronograph functions. The actual energy source, take-off location, coupling, transmission, counter drive and reset-energy path are family-specific open decisions.

A valid comparison requires:
1. approved functional loads and operating states for each family;
2. matched measurement methods and named measurement interfaces;
3. torque/speed/power data with uncertainty and source revision;
4. chronograph OFF/ON rate and amplitude comparison;
5. switching/reset transient characterization;
6. friction, lubrication, wear and service assessment.

No common energy budget or component reuse claim is made.

## 6. Failure-mode comparison

| Failure class | Common concern? | Family-specific work |
|---|---|---|
| Failure to start | Yes, if start function adopted | Control and engagement design |
| Failure to stop | Yes, if stop function adopted | Arrest/disengagement design |
| Elapsed-time accumulation error | Yes, if timing function adopted | Resolution, range and calibration |
| Counter carry/indexing | Conditional | Each family's totalizer specification |
| Reset not reaching zero | Conditional on reset function | Reset geometry, interlock and zero criteria |
| Invalid command sequence | Yes at vocabulary level | Family-specific transition rules |
| Excess energy demand | Yes as an engineering concern | Independent load measurement and power path |
| Wear / contamination | Yes as a reliability concern | Materials, lubrication and service architecture |
| Calendar interference | C-01 only under current scope | CIRC calendar scope remains independent/open |

## 7. Decision record

**Established**
- The two families are independent product architectures.
- Chronograph start/stop/reset are useful candidate terms for future cross-family documentation.
- Energy demand, failure analysis, and verification are necessary in both families.

**Not established**
- Identical state machines or command semantics.
- Identical totalizer functions or ranges.
- Shared energy paths, switching mechanisms, clutches, reset components, or counters.
- Any physical interface, dimensional compatibility, or component reuse class.
- Any architecture-gate passage or design freeze.

## 8. Recommended next engineering action

Close the CIRC-CHRONO-01 requirements gate first. Then produce a controlled transition table for each family and compare event semantics, invalid-command behavior, indication boundaries, and measurable performance. Only compatible, approved behaviors should be elevated into a P0/P1 common contract. Physical mechanism design remains family-specific until a later evidence-based review.

## 9. Revision history

| Revision | Change |
|---|---|
| 0.1 | Initial comparison of independently defined functional architectures |
