# WP-73 — Prototype-First C-01 Caliber and Component Strategy

**Document ID:** C01-WP-73  
**Revision:** 0.2  
**Status:** Proposed engineering work package; architecture and component choices not selected  
**Program:** STEWARD C-01  
**Branch:** `steward/smep-001-integration-escapement-explorer-v1`  
**Predecessors:** WP-09, WP-10, WP-13, WP-20, WP-69, WP-72R, WP-SQ-10, WP-SQ-03  
**Next gate:** approved prototype configuration, controlled component interfaces, and evidence-backed make/buy decision

## 1. Purpose

Convert the existing C-01 engineering foundation into a staged, prototype-first development program. Reduce time to the first physical STEWARD movement without duplicating existing subsystem work or weakening C-01's automatic chronograph-first identity.

WP-73 does not create a second movement architecture. WP-20 remains the integrated functional-layout register; WP-07/WP-12 remain the weekday/date calendar authorities; subsystem work packages remain authoritative for their respective engineering domains. Month indication is outside C-01 scope under WP-78 and remains assigned to LUNAR.

The strategy separates early proof of the movement core from later integration of automatic winding, chronograph, and calendar loads. This permits physical learning to begin before every complication is complete.

## 2. Controlled baseline and constraints

C-01 remains an automatic mechanical chronograph with:
- hours and minutes;
- separate continuous running seconds;
- central chronograph seconds;
- 30-minute and 12-hour chronograph totalizers;
- weekday and day-of-month (1–31); no month window or month indication.

The proposed 4 Hz frequency, 60–70 hour power reserve, and -4/+6 seconds-per-day rate goal remain targets or aspirations as recorded in the controlling documents; WP-73 does not promote them to verified results.

The square package remains a product objective, not a frozen movement envelope. No movement dimensions, gear counts, center distances, torque values, materials, tolerances, supplier identities, or manufacturing processes may be invented to close missing data.

WP-72R remains a sampled 2-D gear-planform refinement. It is not continuous-phase proof, exact CAD validation, 3-D clearance validation, or manufacturing acceptance. Its exact-head CI must complete before the new revision is described as CI-validated.

## 3. Prototype strategy

Develop two deliberately connected physical configurations.

### P0 — Movement-core demonstrator

Purpose: obtain the earliest physical evidence that the designed energy-storage, going-train, escapement, and oscillator system can be assembled, wound, run, and measured.

P0 shall prioritize:
- controlled barrel and mainspring interface;
- going-train kinematic and geometric closure;
- escapement and oscillator integration;
- plate, bridge, arbor, pivot, and jewel interfaces;
- assembly, adjustment, lubrication, and service access;
- instrumented running tests.

A manually wound test configuration may be evaluated as a schedule-saving way to isolate the core from automatic-winding development. This is a prototype test configuration only; it does not change the C-01 automatic-winding requirement. The P0 winding choice remains subject to a recorded decision.

### P1 — C-01 integrated prototype

Purpose: integrate the C-01 automatic-winding system, chronograph, weekday/date calendar, and final package interfaces around the proven movement core.

P1 shall evaluate:
- automatic winding and stored-energy replenishment;
- chronograph start, stop, reset, and all required indications;
- weekday/date transitions and correction safety;
- simultaneous complication loads and rate/amplitude changes;
- complete movement packaging, tolerance stack, assembly sequence, and serviceability.

P0 and P1 are staged configurations of the C-01 development program, not separate watch-family architectures. P0 passing does not imply P1 is complete.

## 4. Component make/buy strategy

Prepare an evidence-backed make/buy/partner matrix for each critical component group. The matrix shall compare at least:

1. Fully custom STEWARD component.
2. STEWARD-designed interface using a proven sourced component.
3. Adapted commercial component or subassembly, where technically compatible.

Evaluate, as applicable:
- balance and hairspring;
- escapement wheel, pallet assembly, roller and shock protection;
- mainspring and barrel components;
- jewels, pivots, and standard bearing elements;
- gear wheels, pinions, arbors, and motion works;
- winding rotor, reversers, and reduction works;
- plates, bridges, fasteners, springs, and levers.

For every candidate record: functional requirement, interface definition, authoritative dimensions/data source, tolerance, material, load/energy implications, availability and continuity risk, service/replacement strategy, verification evidence, cost estimate source, and unresolved questions.

A sourced component may accelerate the first prototype while STEWARD retains ownership of the movement architecture, interfaces, integration, and engineering records. Such a configuration must be described accurately as an STEWARD-designed movement using selected sourced components—not as fully in-house manufacture.

No supplier contact, purchase, external spend, or component selection is authorized by this work package.

## 5. Critical-path workstreams

Run the following workstreams in parallel, with integration gates where their interfaces meet:

- **Core geometry:** close the going-train topology, tooth geometry, arbor coordinates, bearings, endshake, and bridge supports using evidence-backed inputs.
- **Regulation:** compare escapement and balance/hairspring strategies; establish the interface and instrumented test plan.
- **Energy:** obtain or measure representative mainspring/barrel torque-angle data; establish a common-boundary energy budget and reserve test method.
- **Automatic winding:** define rotor, support, transmission, direction selection, slipping protection, and barrel interface without blocking isolated P0 core testing.
- **Chronograph:** advance the WP-69 candidate only after source-arbor identity, display convention, geometry, coupling, control, reset, and load assumptions are resolved.
- **Calendar:** continue weekday/date mechanism architecture and correction-safety work under WP-07/WP-12; month indication is excluded from C-01 and remains a separate LUNAR design.
- **Package and structure:** establish controlled datums and a common envelope before asserting physical fit.
- **Verification and manufacturing:** define prototype drawings, inspection points, assembly sequence, test fixtures, and traceable acceptance records.

Each workstream shall publish its inputs, outputs, interface dependencies, evidence state, and blocking decisions. Parallel work must not create incompatible independent geometries.

## 6. Required deliverables

1. P0/P1 configuration definition and requirements traceability.
2. Critical-path dependency map and risk register.
3. Component make/buy/partner matrix with source provenance.
4. Controlled interface register for the P0 core.
5. Updated energy and torque data requirements, with measurement boundaries.
6. Dimensioned P0 CAD assembly and drawing set when authoritative dimensions exist.
7. Prototype bill of materials with evidence and estimate sources.
8. Assembly, lubrication, adjustment, and inspection plan.
9. Instrumented P0 verification protocol.
10. P1 integration plan covering automatic winding, chronograph, and weekday/date calendar.

## 7. Evidence gates

### G73-A — Architecture readiness
- P0 functions and exclusions are explicit.
- Interfaces have named datums, units, and controlled revisions.
- Every selected component has traceable authoritative data.
- No unresolved assumption is silently treated as a design fact.

### G73-B — Digital prototype readiness
- Complete P0 CAD assembly exists.
- Gear meshes, axial clearances, arbor/pivot supports, and assembly access are checked.
- Tolerance and load assumptions are recorded.
- The energy budget is populated only with measured, supplier-confirmed, or explicitly bounded inputs.

### G73-C — Physical prototype readiness
- Drawings, BOM, inspection criteria, and assembly instructions are controlled.
- Manufacturing capability and inspection method are identified.
- A human design review authorizes fabrication and any associated expenditure.

### G73-D — Running-core evidence
- P0 winds and runs on a documented test setup.
- Rate, amplitude, beat error, power behavior, and repeatability are recorded under defined conditions.
- Failures and adjustments are traceable.
- No P1 capability is inferred from P0 results.

## 8. Explicit exclusions and authority

WP-73 does not:
- select a proprietary escapement or freeze an architecture;
- declare any current gear candidate collision-free in continuous motion;
- establish a final movement diameter, thickness, or square package fit;
- claim a 60–70 hour reserve or specified daily rate;
- claim a complete in-house supply chain or manufacturing capability;
- authorize procurement, supplier engagement, fabrication, publication, design freeze, merge, or deployment.

All architecture selections, design freezes, spending, procurement, and fabrication require explicit human approval. Existing work packages and their evidence boundaries remain authoritative.

## 9. Immediate next engineering actions

1. Reconcile the WP-09/WP-10 subsystem definitions with the WP-13/WP-20 integration registers and the current escapement-interface work.
2. Identify the minimum complete P0 core and list every missing physical input.
3. Build the component make/buy matrix without selecting suppliers or purchasing parts.
4. Define the P0 datum and interface contract before committing to a dimensioned CAD assembly.
5. Keep WP-72R CI and its sampled-refinement evidence separate from the P0 physical-clearance and running tests.

**Success criterion:** STEWARD reaches an instrumented, physically running movement-core prototype sooner, while preserving a traceable path to the complete C-01 automatic chronograph and calendar architecture.
