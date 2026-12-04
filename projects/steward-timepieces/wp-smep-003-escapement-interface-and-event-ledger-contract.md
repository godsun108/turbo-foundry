# C-01 Escapement Interface and Event-Ledger Contract

- **Document ID:** SEB-C01-WP-SMEP-003
- **Revision:** 0.1
- **Status:** Controlled schema / interface register; architecture and geometry remain open
- **Software:** `tools/c01_escapement_interface.py`
- **Verification:** `tools/test_c01_escapement_interface.py`
- **Authority references:** WP-09, WP-28, WP-SQ-08, WP-SQ-09, WP-SQ-10

## 1. Design disposition

WP-SQ-09 recommends a conventional Swiss lever as the reference baseline and a Co-Axial-family arrangement as the principal challenger. This recommendation is not an approved selection. Detent remains a comparator. No escapement architecture, wheel tooth count, event convention, pallet geometry, lift angle, balance inertia, hairspring stiffness, torque limit, or shock requirement is frozen.

The register supports three explicit comparison labels: `swiss_lever_reference`, `coaxial_family_comparator`, and `detent_comparator`. These labels are study configurations, not design approvals. Co-Axial-family geometry must be original and independently developed; this contract does not import proprietary dimensions or tooth forms.

## 2. Reuse of existing engineering authorities

- WP-SQ-10 remains the source for the ten interface IDs and functional event vocabulary.
- WP-SQ-08 and WP-25 remain the authorities for conditional event/speed mathematics. This tool does not duplicate their kinematic solver.
- WP-28 remains the measurement-driven authority for torque, speed and energy at named interfaces.
- WP-09 remains the balance/escapement measurement and acceptance framework.
- WP-55's sampled contact analysis is scoped to chronograph control candidates and circular envelope screening. It is not represented as an escapement contact solver.
- Existing C-01 CAD and geometry utilities remain the geometry-validation/generation infrastructure. This contract only provides escapement-specific interface traceability and event semantics.

## 3. Ten controlled mechanical interfaces

The software requires the complete WP-SQ-10 register:
1. ESC-IF-01 — final going-train arbor to escape-wheel input
2. ESC-IF-02 — escape-wheel locking surface to locking pallet/lever
3. ESC-IF-03 — escape-wheel impulse surface to impulse recipient
4. ESC-IF-04 — lever/fork to balance roller/impulse jewel
5. ESC-IF-05 — balance/roller to safety element
6. ESC-IF-06 — lever/fork to banking limits
7. ESC-IF-07 — moving elements to plate/bridge/jewel supports
8. ESC-IF-08 — contact pairs to lubrication process
9. ESC-IF-09 — escapement to shock-protection system
10. ESC-IF-10 — escapement to timing instrument

An interface can remain `open` without fabricated component IDs, geometry references, dimensions or evidence. Candidate-or-higher records require named component endpoints, a definition and evidence provenance. Reviewed/approved/measured records additionally require a geometry reference. All statuses remain subject to design-authority approval.

## 4. Event ledger semantics

Each event is a distinct record with:
- unique event ID, cycle ID and strictly increasing sequence per component/cycle;
- named component, event type, trigger, before/after functional state and source revision;
- optional contact-pair reference;
- explicit boolean identifying whether the event advances a wheel.

Only `wheel_advancement` may set `advances_wheel=true`. Such an event must identify the wheel component and continuous/unwrapped angular position before and after the event. The tool counts only these explicit records and reports net angular advance.

The ledger does not infer:
- that release equals wheel advancement;
- that impulse equals wheel advancement;
- that one tooth advances per event;
- events per beat or per complete balance cycle;
- events per wheel revolution;
- a tooth count from an angular increment;
- an event's physical validity from a plausible label.

Those relationships require selected architecture, complete geometry, instrumented evidence and review under WP-SQ-08/WP-25.

## 5. Acceptance criteria

- All ten interface IDs and their prescribed types are present exactly once.
- Component and contact-pair identifiers are unique and references resolve.
- Event IDs are unique; event sequence increases per component/cycle.
- Only explicit wheel-advancement events carry wheel-angle deltas.
- Advancement records use unwrapped angles and non-zero angular displacement.
- The starter register contains no invented component geometry or event count.
- Release gate remains closed until unresolved interfaces, architecture approval, component/contact-pair registers and event evidence are addressed.

## 6. Explicit limitations

This is a data-contract and consistency validator. It is not a geometric contact solver, kinematic simulation, rigid-body dynamics engine, tribology model, finite-element model, tolerance analysis, shock simulation, timing instrument, manufacturing drawing or physical validation. A valid software record does not prove a mechanically realizable or safe escapement.

## 7. Next decision gate

First resolve whether the conventional Swiss lever remains the baseline candidate or whether the Co-Axial-family challenger warrants a parallel original-design package. Then establish exact component roles and surface identities from controlled references. Only after that should geometry inputs, contact normals, clearances, lock/draw/drop/impulse definitions, and motion laws be populated. Preserve the square C-01 package as a constraint to be checked, not as proof of fit.
