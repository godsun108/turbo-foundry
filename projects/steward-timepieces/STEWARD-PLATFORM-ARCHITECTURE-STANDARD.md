# STEWARD PLATFORM ARCHITECTURE STANDARD

**Document ID:** SPAS-001  
**Revision:** 0.1  
**Status:** Proposed standard for engineering review; not a released product specification  
**Date:** 2026-11-30  
**Authority:** STEWARD Horological Magna Carta (SHMC-001)  
**Applies to:** All STEWARD watch families, movement platforms, modules, interfaces, and derivatives

## 1. Purpose

This standard converts SHMC-001 into repeatable architecture rules. It establishes how STEWARD defines a watch, partitions its engineering, controls interfaces, evaluates reuse, and proves readiness without forcing every design into one movement outline.

It is a program-level architecture standard. It does not select C-01's movement, escapement, chronograph, calendar, display, case geometry, or any future watch architecture.

## 2. Normative language and evidence states

- **Shall** means mandatory within the stated scope.
- **Should** means recommended; a deviation requires a recorded rationale.
- **May** means permitted.
- **Not defined** means the required information has not been established.
- **Not evaluable** means available evidence is insufficient to judge the requirement.
- **Candidate / unselected** means an alternative is under study, not approved.
- **Verified** means a stated method produced recorded evidence against a defined criterion.
- **Released** means an authorized human design authority approved a controlled revision.

Requirements, assumptions, calculated predictions, simulations, measured results, supplier data, and released specifications shall remain distinguishable in every artifact.

## 3. Architecture principles

1. Begin with the identity, use, and requirements of each watch—not a presumed common movement.
2. Partition the design by function, interfaces, loads, state behavior, and service responsibility.
3. Reuse only where evidence demonstrates compatibility and net benefit.
4. A common functional interface does not establish geometric, tolerance, energy, or service compatibility.
5. No universal movement diameter, thickness, plate outline, gear train, rotor, hand stack, or complication arrangement is implied.
6. A square, circular, rectangular, tonneau, or other case family may use a purpose-built or adapted movement.
7. A candidate remains unselected until a recorded decision cites the required evidence and approver.
8. Software checks and visualizations support engineering; they do not certify a physical mechanism.

## 4. Required architecture layers

Every watch-family architecture shall identify the following layers. A layer may contain multiple assemblies or be integrated physically, but its responsibilities and interfaces shall remain explicit.

| Layer | Responsibility | Typical contents |
|---|---|---|
| L0 — Product requirements | Intended use, functions, performance, environment, ownership and service goals | Requirements, use cases, acceptance criteria |
| L1 — Energy and movement core | Store, transmit and regulate energy; provide base timekeeping | Mainspring/barrel, winding, train, escapement, oscillator, motion works |
| L2 — Complications | Additional timed, counted, calendar or auxiliary functions | Chronograph, calendar, moon phase, alarm, power indication |
| L3 — Indication and human interface | Convert mechanical states into readable user information and controls | Hands, registers, discs, apertures, scales, crown, pushers, correctors |
| L4 — Package and environment | Contain, protect, locate and seal the watch | Case, bezel, crystal, dial opening, caseback, seals, attachment |
| L5 — Structure and service | Carry loads and enable assembly, adjustment, inspection and repair | Main plate, bridges, supports, bearings, fasteners, service paths |
| L6 — Verification and lifecycle | Establish evidence, configuration, production and service control | Analysis, CAD, tolerances, test, inspection, BOM, service records |

Architecture reviews shall identify cross-layer dependencies rather than assume layer independence.

## 5. Module boundaries

Each watch shall identify which functions are modules, integrated mechanisms, or unresolved allocations. The following are functional domains, not a requirement to make every domain physically detachable:

- Energy storage and winding.
- Going train and motion works.
- Oscillator, escapement and regulation.
- Chronograph drive, control, coupling, reset and indication.
- Calendar drive, state logic, correction and indication.
- Other complications.
- Display and hand-stack system.
- Case controls and external user interface.
- Structural support and service access.

For each domain, record its responsibility, owned state, inputs, outputs, operating modes, loads, interfaces, failure effects, adjustment needs, and service boundary. Do not split a mechanism into modules where the split creates an unsafe, unserviceable, or mechanically incoherent interface.

## 6. Interface contract requirements

Every controlled interface shall have a unique ID and an interface contract based on the template in `templates/module-interface-contract.md`.

At minimum, the contract shall define:

1. Provider and receiver, including assembly/module identity and revision.
2. Functional purpose and direction of exchange.
3. Named physical datum or logical reference frame.
4. Inputs, outputs, states, events, timing and operating modes.
5. Loads and constraints applicable to the interface: torque, force, energy, speed, contact, temperature, shock, sealing or other relevant quantities.
6. Geometry, tolerance, material, finish, lubrication and fit requirements where applicable—or explicitly mark them not defined.
7. Failure modes, safe state, misuse and abnormal operating conditions.
8. Assembly, adjustment, inspection, removal and service access.
9. Verification method, acceptance criteria, evidence reference and reviewer.
10. Revision compatibility, dependencies, provenance and approval status.

An interface shall not be declared standardized until its scope, boundary conditions, tolerances, loads, failure behavior, verification method, and compatibility rules are controlled. Unknown values shall remain unknown; they shall not be filled with illustrative values.

## 7. Platform interface classes

Use these classifications to avoid confusing a reusable convention with a frozen physical interface:

- **P0 — Documentation convention:** identifiers, metadata, revision and evidence formats.
- **P1 — Functional contract:** defined behavior and signal/event meaning; physical geometry may remain open.
- **P2 — Controlled physical interface:** datums, geometry, loads, tolerances and verification are approved for a stated compatibility scope.
- **P3 — Qualified reusable module:** a specific module revision has passed defined verification and lifecycle review for named applications.

A higher class requires all lower-class obligations plus its additional evidence. Classification is scoped: a P2 interface qualified for one family is not automatically universal.

## 8. Watch-family variation and packaging

Every new watch family shall have its own family brief using `templates/watch-family-architecture-brief.md`.

The brief shall define the product identity, required functions, display intent, case family, package constraints, movement strategy, service objectives, environmental requirements, and open decisions.

The architecture shall distinguish:
- External case envelope.
- Movement structural envelope.
- Dial and display envelope.
- Crystal and hand-clearance envelope.
- Axial stack and datum scheme.
- Control-axis and user-access envelope.
- Structural supports and attachment points.
- Assembly, removal and service paths.

A case outline does not define the movement outline. A square case does not require a square plate; a circular case does not require a circular movement. Such choices require a documented engineering rationale and evidence.

No family may inherit another family's dimensions or interface compatibility by visual resemblance or naming alone.

## 9. Reuse and derivative classification

Every proposed reused subsystem shall be classified before integration:

| Class | Meaning | Required decision basis |
|---|---|---|
| R1 — Shared proven module | Same controlled module revision and compatible interfaces | Evidence of scope compatibility, loads, tolerances, service and verification |
| R2 — Adapted module | Existing design changed for a new application | Change-impact analysis, revised interfaces, re-verification plan |
| R3 — Purpose-built subsystem | New architecture or module for the application | Requirements, alternatives, design basis and verification plan |

Reuse review shall compare functional suitability, energy and rate impact, dimensional/axial fit, structural loads, tolerance stack, reliability, manufacturability, serviceability, supply risk, and lifecycle cost where relevant.

A module is not R1 merely because it shares a name, appearance, nominal function, or historical source. Any change affecting an interface, load, material, process, tolerance, state behavior, or service method triggers a documented impact review.

## 10. Requirements traceability and verification

Every requirement shall have a unique identifier, source, rationale, priority, verification method, acceptance criterion, owner, and status. Each design element shall trace to the requirements it satisfies; each requirement shall trace to design elements and evidence.

Use the SHMC-001 evidence ladder:
1. Concept.
2. Functional definition.
3. Analytical verification.
4. Geometric verification.
5. Prototype verification.
6. Design validation.
7. Production release.

Evidence shall identify the exact configuration and revision tested. A result on one configuration shall not silently qualify a changed configuration.

A verification record shall state method, equipment/software and version, inputs, assumptions, uncertainty or limitations, acceptance criteria, result, deviations, evidence location, reviewer and date. A missing result is not a pass. A software test is evidence only for the software behavior it actually tests.

## 11. Architecture review gates

| Gate | Minimum exit condition | Authority |
|---|---|---|
| G0 — Family intent | Approved brief and initial requirements baseline | Human product/design authority |
| G1 — Functional architecture | Functions, module allocations, states and candidate interfaces documented | Human engineering authority |
| G2 — Interface baseline | Interface contracts complete to required class; unresolved items visible | Human engineering authority |
| G3 — Design definition | Controlled geometry, calculations, tolerance and risk records available | Human engineering authority |
| G4 — Prototype readiness | Build package, inspection plan, safety review and procurement approval | Explicit human approval |
| G5 — Validation | Defined use and acceptance requirements demonstrated on identified configuration | Human validation authority |
| G6 — Production release | Drawings, BOM, processes, inspection, service, supply and approvals complete | Explicit human release authority |

Passing a gate is a recorded decision, not an automatic consequence of a checklist or automated agent. A gate may be conditional or rejected with actions recorded.

## 12. Compatibility and configuration control

Maintain a compatibility matrix for platform interfaces and modules. Each entry shall state provider revision, receiver revision, interface class, approved application scope, evidence, restrictions and status.

Statuses shall be explicit: proposed, under evaluation, verified for stated scope, released for stated scope, superseded, or prohibited. Never infer compatibility from a successful build, shared identifier, or passing unrelated test.

Changes shall include affected requirements, interfaces, modules, watch families, tests, drawings, service instructions and supplier dependencies. Preserve superseded revisions and decision history.

## 13. Service, manufacturing and procurement

Architecture reviews shall consider assembly order, adjustment access, inspection, lubrication, disassembly, replacement parts, specialist tools, repair risk and long-term support from the outset.

Manufacturing feasibility requires process capability, tolerances, material and finish definition, inspection strategy, supplier evidence and cost basis. CAD geometry alone is not manufacturing evidence.

Procurement, supplier commitments, tooling, paid services and external expenditure require explicit human authorization. Automated systems may prepare recommendations and records but shall not independently authorize these actions.

## 14. Decision records and unresolved issues

Every architecture selection shall record alternatives, requirements affected, evidence reviewed, assumptions, risks, trade-offs, dissent, decision owner, approval date, configuration and reopening conditions.

If evidence is insufficient, retain the alternatives as unselected and identify the missing evidence. Do not rank candidates using invented scores or convert qualitative preference into a technical selection.

## 15. C-01 application

C-01 is the first reference application of this standard, not the universal platform template. Its chronograph-first functional identity, calendar scope and active square-package objective remain governed by its controlled requirements and work packages.

C-01 may establish reusable practices or interfaces only after the relevant evidence and review. Future circular, square, rectangular, tonneau or experimental watches shall receive their own family brief and architecture review. C-01 geometry shall not be inherited by default.

## 16. Required architecture deliverables

For each watch family, the architecture baseline shall contain, as applicable:

- Family architecture brief and requirements traceability.
- Functional block diagram and module allocation.
- Interface register and completed interface contracts.
- Energy, kinematic, state-transition and load analyses.
- Package/datum scheme and controlled geometry.
- Risk, failure and service analyses.
- Reuse/adaptation/new-design classification.
- Verification and validation plan.
- Compatibility matrix and configuration/change records.
- Architecture decisions and gate approvals.

Applicability and omissions shall be justified in the family brief.

## 17. Conformance and amendment

A watch-family architecture conforms when the applicable deliverables exist, mandatory interface and evidence fields are addressed, unresolved items are visible, and the required human review gate is recorded. Conformance does not itself certify physical performance or authorize production.

Amendments require a new revision, rationale, impact review and approval. This proposed revision creates no physical design freeze and no authority to purchase, manufacture, or release a watch.

## Revision history

| Revision | Date | Change | Status |
|---|---|---|---|
| 0.1 | 2026-11-30 | Initial program-level architecture standard derived from SHMC-001 | Proposed for review |
