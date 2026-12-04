# WP-74 — P0 Movement-Core Geometry and Interface Definition

**Document ID:** C01-WP-74  
**Revision:** 0.1  
**Status:** Initial controlled interface baseline; physical dimensions intentionally TBD  
**Program:** STEWARD C-01  
**Branch:** `steward/smep-001-integration-escapement-explorer-v1`  
**Predecessor:** WP-73 Prototype-First C-01 Caliber and Component Strategy  
**Authorities:** WP-09 balance/escapement; WP-10 gear train/energy; WP-13 complete integration; WP-20 integrated parametric layout

## 1. Purpose

Create the first machine-checkable P0 movement-core interface baseline and define the evidence required before a dimensioned assembly can be claimed. WP-74 connects the barrel, going train, escapement, oscillator, supporting structure, and bearing interfaces without inventing missing dimensions or selecting unapproved components.

WP-74 is a geometry/interface definition package. It is not a completed CAD assembly, a selected caliber architecture, a prototype drawing set, or manufacturing release.

## 2. P0 scope boundary

P0 exists to prove a physical mechanical core: energy storage and delivery, going-train motion, escapement operation, balance oscillation, structural support, winding/setting access as applicable, and instrumented running.

The P0 winding configuration remains open. A manual-wind demonstrator may be evaluated to isolate the core, but this does not remove C-01's automatic-winding requirement. Chronograph and calendar complications are outside the P0 core demonstrator unless a controlled interface test explicitly requires a representative load. They remain in P1 integration.

## 3. Coordinate and datum policy

Carry forward WP-20's dial-side convention:
- origin at nominal movement/dial center;
- +X toward 3 o'clock;
- +Y toward 12 o'clock;
- XY coordinates in millimetres only after an approved physical datum establishes scale;
- all Z positions referenced to one approved axial datum.

No movement diameter, thickness, dial-opening radius, center distance, arbor coordinate, layer height, tolerance, or envelope is inferred from a concept drawing or normalized dial coordinate.

Each geometry-controlled component ultimately requires:
- unique component ID and revision;
- XY center and/or controlled profile;
- Z minimum and maximum;
- named datum and functional layer;
- material and process specification;
- tolerance and inspection method;
- source drawing/model and evidence status;
- interface owner and reviewer.

## 4. P0 component/interface register

The initial machine-readable register is `data/c01-wp74-p0-interface-register.json`.

It records functional elements and candidate energy/support relationships. IDs describe functional roles, not a claim that each role is a separate physical part. Physical topology, exact gear stages, arbor axes, bearing types, and plate/bridge split remain unselected.

Initial functional components:
- barrel and mainspring energy store;
- going-train transmission;
- escapement;
- balance/hairspring oscillator;
- mainplate and bridge/support structure;
- pivot/jewel bearing interfaces.

Initial interfaces:
- barrel output to going-train input;
- going-train output to escapement input;
- escapement impulse/locking relationship to oscillator;
- rotating elements to bearing/support structure.

These are functional interface statements only. They do not prescribe a particular wheel count, gear ratio, escapement design, arbor arrangement, or winding architecture.

## 5. Interface contract

Every interface shall state:
1. Stable interface ID and revision.
2. Source and target component IDs.
3. Function and transmitted quantity (motion, torque, impulse, support, or location).
4. Coordinate/datum reference.
5. Required geometry and tolerance fields, or an explicit TBD state.
6. Load, speed, energy, or clearance requirements with source and units when known.
7. Evidence source and confidence/status.
8. Verification method and responsible reviewer.

Candidate or open interfaces must not be treated as physically closed. A physical interface can be promoted only when both sides have controlled geometry and compatible tolerances, and the assembled relationship has been checked.

## 6. Geometry closure sequence

### G74-1 — Input provenance
Collect source-controlled component data for candidate barrel/mainspring, escapement, balance/hairspring, jewels, and any standard elements. Distinguish measured, supplier-confirmed, derived, assumed, and TBD values. Record measurement conditions and uncertainty.

### G74-2 — Functional topology
Close the energy and motion path from barrel through the going train to the escapement and oscillator. Reconcile the path with WP-10. Do not choose tooth counts independently of the complete kinematic path.

### G74-3 — Datums and envelope
Approve the movement center, axial datum, candidate plate envelope, and package constraints before assigning physical XY/Z coordinates. Reconcile these with WP-13 and WP-20. Keep the square case/package objective distinct from the internal movement envelope.

### G74-4 — Bearings and supports
Define arbor/pivot axes, bearing and jewel interfaces, endshake/side-shake requirements, plate and bridge support, screw access, and assembly sequence. All values require source data or explicit engineering derivation and review.

### G74-5 — Digital assembly
Build the dimensioned P0 CAD assembly from controlled component models. Check gear contact and clearance, axial stack, arbor support, endshake, tool access, assembly/disassembly path, and tolerance sensitivity. WP-72R sampled 2-D mesh results are supporting evidence only, not a substitute for CAD or 3-D checks.

### G74-6 — Prototype definition
Release drawings, BOM, inspection characteristics, assembly/lubrication/adjustment procedure, test fixture interfaces, and acceptance protocol only after G74-1 through G74-5 are reviewed.

## 7. Required analyses and verification

- Kinematic closure of the full P0 going train.
- Gear geometry and contact validation using the selected tooth system.
- Radial and axial clearance checks, including tolerance stack.
- Barrel torque-angle and usable-energy characterization.
- Energy budget across consistent system boundaries under WP-10.
- Escapement energy demand and oscillator response under WP-09.
- Bearing friction, pivot support, endshake, and side-shake evaluation.
- Assembly, lubrication, adjustment, and service-access review.
- Instrumented running test plan with calibrated measurement equipment.

Acceptance limits must come from approved project requirements, applicable standards, or validated supplier specifications. WP-74 invents no amplitude, rate, beat-error, efficiency, reserve, shock, or clearance limits.

## 8. Current decision register

| Decision | Current state | Closure evidence |
|---|---|---|
| P0 winding configuration | Open | Manual-wind vs other test configuration trade study |
| Barrel/mainspring selection | Open | Controlled data and torque-angle evidence |
| Going-train topology | Open | Complete kinematic solution and load/geometry review |
| Tooth system and dimensions | Open | Approved gear design basis and validated geometry |
| Escapement architecture | Open | WP-09 trade study and instrumented evidence |
| Balance/hairspring source and geometry | Open | Measured or supplier-confirmed data |
| Movement envelope and datums | Open | WP-13/WP-20 common-envelope reconciliation |
| Plate/bridge topology | Open | Support, stiffness, access and assembly analysis |
| Bearing/jewel architecture | Open | Loads, geometry, tolerance and service review |

## 9. Exit gates

**G74-A — Interface baseline:** machine-readable register validates; functional topology and open decisions are explicit.

**G74-B — Geometry-ready:** authoritative component inputs, approved datums, common envelope, and controlled interface dimensions are available.

**G74-C — Digital P0 assembly:** complete dimensioned CAD, interference/clearance checks, tolerance analysis, and assembly/service review are complete.

**G74-D — Prototype-ready:** drawings, BOM, inspection plan, assembly instructions, test fixture and approved acceptance limits are reviewed and explicitly authorized for fabrication.

Passing a software schema test does not pass a mechanical design gate. No geometry, interface, or architecture is considered released solely because this document or its validator exists.

## 10. Immediate next actions

1. Populate the register only from source-controlled WP-09/WP-10 data or measured/supplier-confirmed component information.
2. Resolve P0 winding configuration and core topology through documented trade studies.
3. Reconcile WP-13/WP-20 datum and envelope requirements.
4. Establish the barrel-to-escapement kinematic and energy path.
5. Build CAD only after source geometry and interfaces are controlled.

**Success criterion:** a traceable, dimensionally closed P0 core assembly that is ready for engineering review and prototype planning—without mistaking a functional register or sampled calculation for a physically validated movement.
