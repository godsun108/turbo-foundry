# STEWARD TIMEPIECES

**Program status:** Foundational engineering and platform development  
**First reference movement:** STEWARD C-01  
**Governing charter:** [STEWARD Horological Magna Carta](STEWARD-HOROLOGICAL-MAGNA-CARTA.md)

## Program purpose

STEWARD is a horological engineering program intended to develop a family of original mechanical watches—not one movement or one case shape.

Future designs may be circular, square, rectangular, tonneau, integrated, modular, or experimental. Each watch may use a shared proven subsystem, a controlled common interface, an adapted architecture, or a purpose-built movement. Reuse is valuable when it improves the result; it is not a requirement when it compromises the design.

The Magna Carta establishes the program's governing principles. Controlled requirements and work packages remain the technical authorities for each watch and subsystem.

## First reference program: C-01

C-01 is the first integrated proving ground for the program. Its defining intent is an automatic mechanical chronograph with:

- Hours and minutes.
- Central chronograph seconds.
- Separate continuous running seconds.
- 30-minute and 12-hour chronograph totalizers.
- Weekday and day-of-month.
- Twelve-position month indication, with a month-name window preferred.

Chronograph function is the primary complication priority. The square package remains an active engineering objective, not a frozen physical design. The current common-envelope work compares multiple display and calendar candidates without claiming physical fit.

## Machine-readable platform registry

[Platform Registry SPR-001](platform-registry.json) is the machine-readable inventory of functional modules, interfaces, watch families, compatibility status, verification evidence, and unresolved decisions. It currently records the C-01 square reference family and a separate circular chronograph concept family.

The registry is deliberately evidence-gated: module reuse remains unassessed, interfaces remain proposed and physically undefined, compatibility and verification are unassessed, and no interface is released. The circular concept inherits no C-01 geometry or modules. Validate the registry with `python3 projects/steward-timepieces/tools/steward_platform_registry.py`; its regression tests run in Foundry CI.

## Platform architecture

The program separates the following concerns so future watches can evolve independently:

1. Requirements and functional identity.
2. Movement core: energy, winding, going train, regulation, and motion works.
3. Complication modules: chronograph, calendar, and future functions.
4. Display architecture: hands, registers, windows, discs, and legibility.
5. Package architecture: case, dial opening, crystal, caseback, controls, and structural boundaries.
6. Service architecture: bridges, bearings, fasteners, assembly, adjustment, and repair access.
7. Verification: analysis, controlled geometry, prototype testing, and validation.

A shared functional interface does not prove physical compatibility. Each derivative watch must have its own controlled requirements, envelope, interface review, and verification evidence.

## Platform architecture standard

The proposed [STEWARD Platform Architecture Standard](STEWARD-PLATFORM-ARCHITECTURE-STANDARD.md) translates the Magna Carta into repeatable architecture rules for every watch family. It defines architecture layers, module boundaries, interface classes, reuse classifications, evidence requirements, and human review gates.

Two working templates support the standard:
- [Module Interface Contract](templates/module-interface-contract.md)
- [Watch-Family Architecture Brief](templates/watch-family-architecture-brief.md)

These documents are proposed for review. They do not freeze C-01 geometry, select a movement architecture, or establish universal physical interfaces.

## Engineering principles

1. Mechanical integrity, accuracy, durability, legibility, and serviceability are first-order design requirements.
2. Distinguish requirements, assumptions, candidate designs, calculated values, measured results, and released specifications.
3. Never invent dimensions, tooth counts, forces, torque, energy, tolerances, or supplier facts to fill a gap.
4. Missing evidence means not evaluable—not passed.
5. Do not claim superiority over established calibers without comparative test evidence.
6. Preserve provenance, revision history, design decisions, and service documentation.
7. Automated tools may assist and recommend; they do not approve design freezes, physical safety, spending, procurement, or production release.
8. Prototype and production progression require explicit human review and evidence.

## Initial C-01 targets and status

| Parameter | Current status |
|---|---|
| Frequency | 4 Hz / 28,800 vph proposed target; verification required |
| Power reserve | 60–70 hours aspirational; energy and barrel feasibility not demonstrated |
| Rate | −4/+6 s/day proposed acceptance goal; test protocol required |
| Chronograph coupling | Candidate architecture; not selected |
| Chronograph control | Candidate architecture; not selected |
| Calendar | Month and day functions in scope; mechanism selection remains open |
| Case/package | Square is an active objective; physical envelope not frozen |
| Service support | Long-term service strategy required before product release |

These are not production specifications or measured results.

## Development discipline

The program progresses through requirements, functional definition, analytical verification, controlled geometry, prototype verification, design validation, and production release. A software test does not prove a physical watch; a rendering does not prove fit; and a prototype does not by itself authorize production.

## Current repository boundary

This repository contains engineering requirements, architecture studies, models, calculations, verification plans, and decision records. It does not yet contain a validated production movement, released manufacturing drawings, or a manufactured prototype.

## Independent watch-family architecture briefs

The family architecture work now has two separate starting baselines:
- [C-01 family architecture brief](families/C-01-ARCHITECTURE-BRIEF.md): square, automatic, chronograph-first, with weekday/date/twelve-position month requirements. Existing candidate mechanisms and package studies remain unselected.
- [CIRC-CHRONO-01 family architecture brief](families/CIRC-CHRONO-01-ARCHITECTURE-BRIEF.md): independent circular mechanical chronograph concept. Winding, indications, totalizer range, movement and chronograph architecture remain open for its own G0 requirements decision.
- [Family architecture comparison FAC-001](families/FAMILY-ARCHITECTURE-COMPARISON-001.md): distinguishes shared functional concerns from family-specific mechanical architecture and identifies only preliminary P0/P1 contract candidates.

No movement geometry, physical interface, module reuse, or compatibility is inherited between these families. No P2/P3 interface or R1/R2 reuse claim is made. Both briefs are proposed for human review; neither passes an architecture gate or authorizes procurement, manufacture, or release.
