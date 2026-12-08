# WP-93 — STEWARD C-01 Buildability Requirements Baseline

**Document ID:** WP-93  
**Revision:** 0.1  
**Status:** Engineering baseline proposal; not a released specification  
**Program:** STEWARD Timepieces  
**Target family:** C-01 square automatic chronograph  
**Branch:** `steward/c01-wp79-calendar-drive-correction-contract-v1`  
**Authority:** SHMC-001 and SPAS-001  
**Predecessors:** C-01-requirements.md, FAC-002, WP-70 through WP-92  
**Decision boundary:** Requirements and buildability planning only. No design freeze, geometry release, procurement, fabrication, external supplier commitment, or physical assembly is authorized.

---

## 1. Executive objective

Define the minimum engineering evidence needed to turn C-01 from a documented concept and partial subsystem studies into a physically buildable, testable mechanical wristwatch movement.

The program objective is a movement that can be:
1. manufactured from controlled drawings and process specifications;
2. assembled with documented tools, sequence, lubrication, and adjustment procedures;
3. wound and operated using its own mechanical energy store;
4. regulated to provide continuous timekeeping;
5. operated through the specified chronograph functions without unacceptable disturbance to timekeeping;
6. inspected, serviced, repaired, and reassembled;
7. validated against recorded acceptance criteria on an identified physical configuration.

A CAD model, ratio calculation, kernel-valid STEP file, passing software test, or supplier catalogue entry is not equivalent to a working movement. Each is evidence for a limited claim only.

## 2. Product definition — C-01

C-01 is the first STEWARD square automatic chronograph movement. Its identity is chronograph-first, with conventional timekeeping and a simple manually corrected weekday/date calendar.

### 2.1 Required functions

| ID | Function | Baseline status |
|---|---|---|
| C01-F-001 | Display hours and minutes | Required |
| C01-F-002 | Central chronograph seconds | Required |
| C01-F-003 | Independent continuous running seconds | Required |
| C01-F-004 | Chronograph elapsed minutes, 30-minute totalizer | Required |
| C01-F-005 | Chronograph elapsed hours, 12-hour totalizer | Required |
| C01-F-006 | Chronograph start, stop, and restart | Required; detailed command behavior to be controlled |
| C01-F-007 | Reset to zero from stopped state | Required |
| C01-F-008 | Automatic winding | Required |
| C01-F-009 | Manual winding | Desired; architecture decision open |
| C01-F-010 | Weekday indication, seven positions | Required |
| C01-F-011 | Date indication, 1–31 | Required |
| C01-F-012 | Independent weekday/date correction preserving the non-selected indication | Required by WP-79 contract; mechanical implementation and safety remain open |
| C01-F-013 | Shorter-month correction by manual date advancement | Required operating procedure; no month-length programming |
| C01-F-014 | Hacking seconds | Desired; decision open |

### 2.2 Explicit exclusions

C-01 base movement shall not include:
- month window or month indication;
- month wheel, month indexing, or month correction;
- annual or perpetual calendar logic;
- flyback or split-seconds chronograph;
- alarm, moon phase, GMT, or power-reserve indication unless separately authorized by a revised requirements decision.

A month-window watch, if pursued, is a separately controlled variant and shall not silently change C-01 scope.

## 3. Evidence language and status discipline

Every value and claim in C-01 engineering records shall be tagged as one of:

- **REQ:** approved or proposed requirement.
- **ASSUMPTION:** temporary input requiring confirmation.
- **CALC:** calculated result with equations, inputs, units, and method.
- **SIM:** simulation result with model and limitations.
- **CAD:** geometric result for a named model revision and kernel/version.
- **SUPPLIER:** externally supplied information with source and revision.
- **MEASURED:** physical measurement with equipment, calibration, method, uncertainty, and specimen identity.
- **TESTED:** physical test result with procedure, conditions, acceptance criteria, and configuration.
- **DECISION:** recorded human-approved selection.

Unknowns shall be written as **not defined** or **not evaluable**, not replaced with plausible-looking nominal values. Candidate architecture does not mean selected architecture. A successful test of a script or CAD kernel does not qualify a physical component.

## 4. Performance targets — provisional, not promises

The existing C-01 requirements file proposes the following targets. WP-93 retains them as provisional engineering targets, not released acceptance limits:

| ID | Target | Current disposition | Evidence still required |
|---|---:|---|---|
| C01-P-001 | 4 Hz / 28,800 vph | Provisional target | Oscillator/escapement feasibility and energy analysis |
| C01-P-002 | 60–70 hour power reserve | Aspirational target | Mainspring/barrel data and measured consumption/efficiency |
| C01-P-003 | −4/+6 seconds per day | Provisional target | Defined test positions, temperature, state of wind, chronograph state, duration and instrument uncertainty |
| C01-P-004 | Low chronograph disturbance | Qualitative target | Quantified amplitude/rate change and energy margin with chronograph off/on |
| C01-P-005 | Repeatable centered reset | Qualitative target | Defined zero-return tolerance, repeated reset test and hand alignment measurement |
| C01-P-006 | Shock robustness | Not defined | Applicable test method, intended use and acceptance limit |
| C01-P-007 | Water resistance | Case-level requirement | Complete cased-watch design and test; not established by movement alone |

No performance number may be advertised as achieved until a representative physical movement passes a controlled test.

## 5. System boundary and functional decomposition

The movement shall be engineered as an integrated system with explicit subsystem responsibilities and interfaces.

| Subsystem | Primary responsibility | Key interfaces / outputs | Current status |
|---|---|---|---|
| Mainspring and barrel | Store and deliver mechanical energy | Barrel arbor, barrel wheel, torque vs. wind state | Not sized / not selected |
| Winding and automatic system | Wind the mainspring from rotor and crown | Rotor, reduction train, reversers/clutch, barrel input | Architecture open |
| Going train | Transmit energy and establish required speed ratios | Wheel/pinion meshes, arbor supports, escapement input | Candidate work exists; not selected |
| Escapement | Meter energy into oscillator | Escape wheel, pallets or alternative, impulse interface | Families studied; none selected |
| Oscillator and regulator | Establish time base | Balance, hairspring, stud/regulator, pivots, shock protection | Not defined |
| Motion works | Drive hour/minute indications | Cannon pinion, minute wheel, hour wheel, hand stack | Not fully defined |
| Chronograph | Start/stop, coupling, counters and reset | Base train take-off, clutch/coupling, control, counters, hands | Functional studies exist; physical architecture unselected |
| Calendar | Advance weekday/date and permit correction | Daily drive, weekday/date wheels, correctors, retention | WP-79 preliminary contract; physical design open |
| Structure | Locate and support all mechanisms | Main plate, bridges, bearing seats, fasteners, datums | Envelope and geometry open |
| Indication stack | Drive and support all hands/discs | Hand heights, clearances, dial plane | Display architecture not dimensionally frozen |
| Case interface | Mount and protect movement | Supports, stem, pushers, dial, caseback clearances | Separate package work required |

The architecture shall identify energy paths, torque paths, reaction loads, motion paths, control paths, and service access for each subsystem. Functional boxes alone are insufficient for design release.

## 6. Buildability gates and prototype ladder

The following gates define evidence required to proceed. Gate completion is a human engineering decision, not an automatic result of a checklist.

### Gate B0 — Requirements and use-case baseline
- Confirm all required indications and operating functions.
- Resolve whether manual winding and hacking are included in the first physical prototype.
- Define intended wristwatch use, expected chronograph duty cycle, winding behavior, service goals, and environmental envelope.
- Define acceptance test conditions for rate, reserve, chronograph function, calendar behavior, and durability.
- Identify all unresolved package constraints without inventing dimensions.

### Gate B1 — Architecture and energy feasibility
- Compare barrel, winding, going-train, escapement, oscillator, and chronograph candidates.
- Establish a traceable energy budget for base timekeeping and each chronograph state.
- Calculate speed ratios and torque margins with explicit loss assumptions and sensitivity bounds.
- Characterize start/stop/reset transient loads.
- Assess chronograph-on/off rate and amplitude risks.
- Record candidate decisions and rejected alternatives with reasons.

### Gate B2 — Kinematic and geometric definition
- Define every gear pair's tooth counts, module or equivalent tooth system, pressure angle where applicable, profile, face width, center distance, backlash, and material assumptions.
- Define arbor axes, bearing supports, axial stack, endshake, side shake, clearances, and datums.
- Check interference, undercut, root strength, tooth contact, swept volumes, and tolerance stack.
- Define chronograph control and reset kinematics and calendar state transitions.
- Verify that all subsystems fit the same controlled coordinate system.
- Mark all provisional geometry clearly; no illustrative dimensions may be treated as released.

### Gate B3 — Manufacturability and process definition
- Assign candidate materials and heat-treatment requirements to each part.
- Identify feasible processes: gear cutting, hobbing, wire/sinker EDM, turning, milling, stamping, spring forming, polishing, plating/coating, and specialist finishing as appropriate.
- Establish achievable tolerances and surface-finish requirements from process capability, not aspiration.
- Identify critical-to-function characteristics and inspection access.
- Obtain supplier capability evidence only through approved inquiry; no purchase or paid commitment.
- Define alternative process/supplier paths for critical parts where feasible.

### Gate B4 — Prototype readiness
- Controlled drawings and revision-matched BOM exist for the intended prototype.
- Assembly sequence, tools, lubrication map, adjustment instructions, and inspection plan exist.
- FMEA and safety review have been performed.
- Parts are inspectable and traceable to supplier/process lot.
- Explicit human approval for procurement and fabrication is recorded.

### Gate B5 — Physical subsystem verification
Use staged prototypes rather than immediately attempting a complete movement:
1. tooth-form and gear-pair coupons;
2. bearing/pivot and arbor fit samples;
3. barrel and winding bench rig;
4. going-train bench rig;
5. escapement/oscillator bench rig;
6. chronograph coupling, switching, counter and reset rig;
7. calendar drive and correction rig;
8. integrated timekeeping movement;
9. integrated chronograph movement.

Each rig shall have its own test procedure, measurement plan, pass/fail limits, configuration ID, and failure log.

### Gate B6 — Integrated movement validation
- Demonstrate self-powered operation through the declared reserve test.
- Measure rate in the defined positions and conditions.
- Compare chronograph stopped and running states.
- Demonstrate start/stop/restart/reset repeatability and counter carry.
- Demonstrate weekday/date changeover and correction safety.
- Inspect wear, lubrication migration, debris, backlash growth, and component damage after endurance cycles.
- Demonstrate service disassembly and reassembly without destructive operations.
- Record deviations and corrective actions.

### Gate B7 — Design validation and release review
- Validate the complete movement against intended use and approved requirements.
- Confirm all drawings, BOM, materials, process specifications, inspection procedures, assembly/service documentation and supplier controls.
- Establish spare-parts and long-term service strategy.
- Human authority reviews and signs release record. No automated pass can release the movement.

## 7. Minimum engineering calculations

The following analyses are mandatory before prototype readiness.

### 7.1 Energy and power
- Mainspring torque versus turns of wind and delivered energy.
- Barrel usable turns, slipping behavior, safety margin and reserve definition.
- Going-train torque/speed propagation.
- Estimated losses at each mesh, bearing, escapement, and complication interface.
- Balance/escapement energy demand.
- Chronograph engagement and running load.
- Calendar changeover and winding transient loads.
- Sensitivity analysis for friction, lubrication, manufacturing variation, and wear.

### 7.2 Gear train and kinematics
- Exact rational speed ratios and direction.
- Tooth-count feasibility and pinion tooth-strength/undercut assessment.
- Center distances and mesh geometry.
- Backlash and tolerance accumulation.
- Contact ratio and interference.
- Arbor coordinate and support geometry.
- Chronograph counter carry and reset kinematics.
- Calendar advancement and independent correction kinematics.

### 7.3 Oscillator and regulation
- Frequency and required escapement beat rate.
- Balance inertia and hairspring stiffness relationship.
- Amplitude envelope over power reserve.
- Positional and temperature sensitivity targets.
- Shock-protection concept.
- Regulation range and adjustment method.
- Lubrication and wear interfaces.

### 7.4 Structure and packaging
- Main plate and bridge deflection under spring, gear and pusher loads.
- Bearing alignment and coaxiality.
- Hand-stack heights and axial clearance.
- Crown/stem and pusher load paths.
- Case support and movement retention.
- Service tool access and assembly/removal paths.

## 8. Required design records

Before Gate B4, the controlled design package shall include:

- requirements traceability matrix;
- system block diagram and energy/torque flow;
- architecture decision records;
- subsystem interface contracts;
- exact-rational train and kinematic calculations;
- barrel and energy budget;
- escapement/oscillator design basis;
- chronograph state, kinematic, torque and reset analysis;
- calendar state, drive, correction and safety analysis;
- full coordinate and axial-stack definition;
- 3D CAD and neutral-format exchange files for the controlled revision;
- tolerance stack and critical-dimension list;
- material/process specifications;
- FMEA and lubrication/wear analysis;
- revision-matched BOM and supplier evidence;
- assembly, regulation, inspection and service procedures;
- prototype verification and validation plans.

## 9. Current evidence inventory and limits

| Work area | Existing evidence | What it proves | What it does not prove |
|---|---|---|---|
| WP-70 dimensional screen | Candidate gear-ratio/contact calculations | Preliminary screening of selected candidate pairs | Final tooth geometry, strength, manufacturability or physical fit |
| WP-71 profiles and arbor screen | Involute profiles and candidate arbor coordinates | Defined mathematical/CAD candidates for that work package | Selected train or validated physical gear meshes |
| WP-72L CAD validation | 32 valid CAD faces; STEP export/import round-trip reported passed | Kernel-valid representation of the supplied tooth profiles | Complete movement assembly, tolerances, material/process capability or physical performance |
| WP-75 / WP-76 | Going-train topology and candidate families | Functional branch role and candidate alternatives | Selected ratios, torque margin or final train |
| WP-80 | Escapement family comparison | Candidate families have been identified | Escapement selection or oscillator performance |
| WP-79 | Weekday/date drive and correction contract | Preliminary functional behavior and software guard semantics | Physical interlock, safe correction mechanism or geometry |
| WP-90 / WP-91 / WP-92 | Omega 2500A reference research and inquiry package | Limits of public reference evidence and a controlled inquiry plan | Any complete Omega geometry or dependency for C-01 |

This inventory is deliberately conservative. The project has useful engineering foundations, but it does not yet have a complete build package or a physically validated timekeeping movement.

## 10. Critical open decisions

The following are blockers to an integrated movement design. They shall be resolved through documented comparisons and calculations, not assumed:

1. Target movement envelope and case/dial interface constraints.
2. Barrel size, mainspring specification, usable turns, torque curve and reserve.
3. Going-train topology and exact ratio set.
4. Escapement family and detailed geometry.
5. Balance inertia, hairspring specification, frequency and shock system.
6. Automatic winding architecture, rotor mass/inertia, bearing and reverser strategy.
7. Chronograph architecture: integrated or modular; coupling type; switching and reset system.
8. Chronograph energy take-off location and allowable timekeeping disturbance.
9. Calendar drive source, changeover window, correction interfaces and physical interlocks.
10. Main plate/bridge structure, bearing system, materials and fastening strategy.
11. Manufacturing route, process capability, inspection methods and realistic cost.
12. Prototype strategy, qualified suppliers and test equipment.

## 11. First physical prototype strategy

The first physical prototype shall be selected to maximize learning while minimizing the number of simultaneously unproven mechanisms.

Recommended sequence:
- **Prototype A — timekeeping core:** barrel, going train, escapement, oscillator and motion works. No chronograph or calendar initially unless their inclusion is necessary to validate a defined interface.
- **Prototype B — chronograph mechanism:** independently test coupling, switching, central seconds, minute/hour totalizers, and reset. Then integrate with the validated timekeeping core.
- **Prototype C — weekday/date mechanism:** validate daily advance, 7-position and 31-position indexing, correction behavior, retention, and misuse protection.
- **Prototype D — integrated C-01:** combine validated subsystems in the controlled plate/bridge architecture and repeat all system tests.

This sequence does not change the final C-01 function set. It separates subsystem learning so a failure can be isolated and corrected.

## 12. Immediate next work package

**WP-94 — C-01 Architecture and Energy Feasibility Trade Study**

WP-94 should begin with the timekeeping core and establish:
1. candidate barrel/mainspring strategies and data required to compare them;
2. candidate going-train ratios consistent with the 4 Hz provisional target;
3. escapement and oscillator candidate interfaces;
4. an explicit energy-budget model with measured/supplier inputs separated from assumptions;
5. a feasibility comparison for the 60–70 hour aspirational reserve;
6. testable criteria for selecting a timekeeping-core architecture.

Chronograph architecture and calendar integration remain parallel subsystem workstreams, but they must not be allowed to obscure the foundational question: can the barrel deliver sufficient energy, through a manufacturable train and escapement, to sustain a stable oscillator for the required duration?

## 13. Authorization and release boundary

WP-93 authorizes documentation and engineering analysis only. It does not authorize:
- selecting or freezing an escapement, barrel, gear train, chronograph, calendar or package;
- converting candidate dimensions into production drawings;
- ordering parts, tools, equipment, donor movements or paid services;
- contacting suppliers or committing to lead times;
- fabrication, machining, assembly, destructive testing or external expenditure;
- merging PR #58 or deploying any project artifact.

All such actions require a separate explicit approval after the relevant evidence and cost/risk details are presented.

## 14. Exit criteria

WP-93 is complete as a proposed requirements baseline when:
- the C-01 function set and exclusions are explicit;
- provisional targets are distinguished from achieved performance;
- subsystem responsibilities and interfaces are mapped;
- buildability gates and prototype ladder are defined;
- mandatory calculations and design records are listed;
- existing evidence and its limits are accurately recorded;
- critical decisions and the next feasibility package are identified.

**Disposition:** WP-93 requirements/buildability baseline drafted. C-01 is not yet build-ready. The next technical priority is WP-94, beginning with the energy and timekeeping core. 
