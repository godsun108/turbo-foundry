# WP-94 — C-01 Architecture and Energy Feasibility Trade Study

**Document ID:** C01-WP-94  
**Revision:** 0.1  
**Status:** Open engineering trade study; no architecture selected  
**Program:** STEWARD C-01 timekeeping core  
**Authority:** SHMC-001, SPAS-001, WP-09, WP-10, WP-25, WP-27, WP-28, WP-75, WP-76, WP-80, WP-93  
**Branch:** `steward/c01-wp79-calendar-drive-correction-contract-v1`  
**Decision boundary:** Analytical framework and candidate comparison only. No component selection, geometry freeze, procurement, supplier commitment, fabrication, or physical assembly is authorized.

---

## 1. Purpose

WP-94 establishes the evidence and calculation path for selecting a buildable C-01 timekeeping core. It focuses on the foundational energy path:

**Mainspring → barrel → going train → escapement → balance/hairspring oscillator.**

The objective is not to produce a plausible-looking tooth schedule. It is to demonstrate that a real spring/barrel system can supply adequate energy and torque over the intended usable run, through a manufacturable and supportable train, to a selected escapement and oscillator, with adequate margin and stable timekeeping.

WP-94 reconciles existing exact-rational kinematic methods with the energy-matching framework in WP-28. It does not replace those authorities or invent missing physical data.

## 2. Controlled design basis

| Parameter | Current basis | Status |
|---|---|---|
| Oscillator frequency | 4 Hz | Project target, not measured |
| Beat convention | 2 beats per full oscillation | Existing WP-09 convention |
| Nominal beat rate | 28,800 vph | Derived target |
| Full oscillation period | 0.250 s at exactly 4 Hz | Derived target |
| Beat interval | 0.125 s at exactly 4 Hz | Derived target |
| Power reserve | 60–70 hours | Aspirational, unvalidated |
| Running seconds output | 1 rev/min | Functional display cadence |
| Minute output | 1 rev/hour | Functional display cadence |
| Rate goal | −4/+6 s/day | Preliminary target; test conditions incomplete |
| Escapement family | Swiss lever / Co-Axial-family / detent / other | Unselected |
| Going-train topology | Candidates A/B/C in WP-76 | Unselected |
| Barrel/mainspring | No controlled part or measured torque-angle curve | Not defined |
| Balance inertia and hairspring stiffness | Measurement or supplier data required | Not defined |

The 4 Hz target does not independently determine escape-wheel RPM. Escape-wheel speed requires a specific escapement event convention and selected geometry. Tooth count alone is insufficient.

## 3. Existing candidate architectures

### 3.1 Going-train topology candidates

WP-76 retains three unselected candidates:

- **A — Conventional center-minute / fourth-wheel seconds.** Center arbor carries the minute indication; a conventional intermediate stage drives a fourth-wheel seconds output.
- **B — Conventional core with relocated seconds take-off.** Retains the conventional core and adds a transfer/idler path to place seconds output where package requirements require it.
- **C — Alternative arbor/package topology.** A purpose-built placement of center, intermediate and seconds arbors while preserving required display cadence.

No candidate is scored or ranked here. The physical envelope, torque/load data, escapement convention, manufacturing limits and bearing/support constraints are incomplete.

### 3.2 Escapement candidates

WP-80 retains:
- E80-A Swiss lever;
- E80-B Co-Axial-family implementation;
- E80-C detent/chronometer-type;
- E80-D another documented architecture, if justified.

No candidate is selected. Each requires a specific implementation and comparable evidence for energy demand, impulse/locking behavior, shock safety, lubrication, manufacturability, adjustment and service.

### 3.3 Barrel and mainspring strategies

The barrel study shall compare only documented candidate classes with traceable data:
- conventional single mainspring and barrel;
- alternative mainspring geometry/material within a conventional barrel architecture;
- other energy-storage architecture only if supported by a defined mechanical design and credible wristwatch-scale evidence.

A dual-barrel or exotic spring arrangement is not automatically an improvement. Any added barrel, coupling, differential or transfer mechanism adds interfaces, losses, packaging, assembly and service burden. It must demonstrate a measurable benefit against a common test boundary.

No barrel diameter, arbor diameter, spring dimensions, spring alloy, torque curve, number of turns, or barrel ratio is assumed in this revision.

## 4. Energy accounting boundary

All energy comparisons shall use a named physical interface and a common time interval. The system boundary must be explicit.

For rotational motion at a defined interface:

[
P(t)=	au(t),omega(t)
]

where torque (	au) is in N·m, angular speed (omega) is in rad/s, and power (P) is in watts.

Energy delivered over an interval is:

[
E=int_{t_0}^{t_1}	au(t),omega(t),dt
]

For a quasi-static torque-angle characterization of a mainspring/barrel:

[
E_{spring}=int_{	heta_0}^{	heta_1}	au(	heta),d	heta
]

These equations do not imply that all stored spring energy is usable at the escapement. Losses, minimum operating torque, slipping bridle behavior, friction, gear mesh efficiency, bearing losses, escapement losses, and required end-of-run margin must be measured or modeled with explicit uncertainty.

### 4.1 Required boundaries

Record separate measurements/calculations at:
1. mainspring/barrel output;
2. going-train input;
3. going-train output at the escapement interface;
4. escapement input;
5. balance impulse interface where instrumentable.

Do not compare torque values from different shaft speeds or different physical planes as if they were directly interchangeable.

### 4.2 Loss accounting

For a defined train stage, an efficiency estimate may be expressed as:

[
eta=rac{P_{out}}{P_{in}}
]

Only use this when input and output power are measured or credibly modeled over matched intervals and states. Do not apply one generic efficiency percentage to the entire movement without evidence. Record stage-level losses and uncertainty wherever possible.

## 5. Kinematic closure requirements

WP-25 remains the exact-rational authority for arbor/gear/mesh topology and unique-path ratio closure.

For each candidate train:
- identify every arbor and its function;
- identify every wheel and pinion fixed to each arbor;
- define each external/internal mesh;
- compute exact compound ratios and direction;
- close the barrel-to-center-minute path;
- close the center-minute-to-seconds path;
- close the train-to-escapement path only when the event convention is explicit;
- record each display take-off and any complication branch separately.

For a simple external mesh:

[
rac{n_{driven}}{n_{driver}}=-rac{z_{driver}}{z_{driven}}
]

The sign represents direction under the adopted convention. Compound ratios are products of exact rational stage ratios.

No tooth counts are selected by WP-94. No floating-point approximation alone is accepted as proof of exact ratio closure.

## 6. Escapement event convention

The relation between balance frequency and escape-wheel speed must explicitly define:
- full balance cycles per second;
- relevant balance events per full cycle;
- locking/release or advance events per escape-wheel revolution;
- whether the count describes impulses, unlocks, tooth advances, or another precisely named event.

With definitions supplied, the conditional bookkeeping relationship is:

[
n_{escape}=60rac{f_{balance},b}{L}
]

where (b) is the declared relevant balance-event count per full cycle and (L) is the declared corresponding event count per escape-wheel revolution.

This is not a universal escapement formula independent of convention. WP-94 does not assign (b) or (L) to any unselected escapement. The selected geometry and its event ledger must establish those values.

## 7. Barrel and mainspring data acquisition specification

Before comparing barrel strategies, obtain a controlled data set for each candidate:

| Data item | Required evidence | Why it matters |
|---|---|---|
| Mainspring material and condition | Manufacturer data or identified sample | Elastic behavior, fatigue and corrosion |
| Spring dimensions and geometry | Controlled drawing or calibrated measurement | Fit, stress and usable travel |
| Torque vs. angular displacement | Calibrated torque-angle test | Stored energy and output envelope |
| Barrel turns / arbor turns | Direct measurement and defined reference | Usable run and gearing |
| Bridle/slipping behavior | Defined automatic-wind test | Overwind protection and repeatability |
| Barrel output speed | Encoder measurement at named boundary | Kinematic closure |
| Torque ripple / hysteresis | Repeated winding and unwind trials | Rate/energy stability |
| Repeatability | Multiple specimens or repeated cycles | Production feasibility |
| Fatigue / set | Validated endurance protocol | Long-term reliability |
| Physical envelope | Datum-controlled drawing/measurement | Package feasibility |

For each test, record specimen identity, revision, temperature, winding procedure, instrument, calibration, sampling rate, uncertainty, operator, raw data and processing method.

Supplier catalogue values may support screening but shall not be substituted for a measured torque-angle curve where actual candidate performance determines feasibility.

## 8. Energy feasibility model

For each reserve state (s), record:
- available barrel torque and speed at the defined output boundary;
- required torque and speed at the matching demand boundary;
- estimated/measured stage losses;
- chronograph stopped/running state as applicable;
- calendar state and event activity;
- temperature and orientation where relevant.

At a matched boundary and compatible speed, the torque margin is:

[
Delta 	au_s=	au_{supplied,s}-	au_{required,s}
]

Power margin is:

[
Delta P_s=P_{supplied,s}-P_{required,s}
]

The model must report torque margin, speed mismatch, power margin, and measurement uncertainty independently. A positive ideal power margin is not proof of sufficient peak impulse torque, correct escapement operation, stable amplitude, or acceptable rate.

A reserve state is not accepted if the supplied and required speeds are incompatible or if the measurement planes differ without a validated transformation.

### 8.1 Reserve envelope

The 60–70 hour objective requires a full-run test from a defined fully wound condition to a defined end-of-run criterion. The criterion must include minimum acceptable amplitude/rate and continued functional operation.

Intermediate reserve-state tests shall be based on measured barrel state or directly recorded elapsed time with a validated state mapping. Do not extrapolate beyond the measured range and label it demonstrated reserve.

## 9. Oscillator and escapement matching

WP-09 and WP-28 control oscillator and escapement verification. WP-94 requires the following before a candidate can pass feasibility review:
- balance inertia and hairspring stiffness measured or traceably sourced;
- selected oscillator frequency and adjustment method;
- selected escapement geometry and explicit event convention;
- measured or validated escapement torque/energy demand;
- amplitude and rate measured across reserve states;
- positional and temperature behavior characterized to approved limits;
- chronograph-on/off matched trials;
- shock safety and service method reviewed.

The ideal torsional oscillator relationship:

[
f_0=rac{1}{2pi}sqrt{rac{kappa}{I}}
]

is a first-order design relation only. It does not include escapement impulse, amplitude dependence, hairspring nonlinearity, friction, positional error or shock.

WP-94 shall not calculate amplitude from shaft power, nor infer a real balance frequency from unmeasured inertia or stiffness.

## 10. Chronograph and calendar load isolation

The P0 core must ultimately supply the complete watch, not only a bare timekeeping rig. However, core feasibility should first be measured without complication loads so their effects can be isolated.

Required paired states:
- base timekeeping, chronograph stopped;
- chronograph running;
- chronograph start and stop transients;
- chronograph reset transient;
- weekday/date changeover;
- calendar correction operation;
- automatic winding input;
- combinations identified by the final use-case duty cycle.

Record matched rate, amplitude, torque/power and functional behavior. The signed differences must be retained. Do not use a single average load factor to hide transient peaks.

## 11. Candidate comparison framework

Candidates shall be compared using the same criteria and evidence quality. Until the evidence is available, mark **not_evaluable** rather than assigning speculative scores.

| Criterion | Evidence needed |
|---|---|
| Kinematic closure | Exact-rational path and explicit event convention |
| Reserve feasibility | Measured torque-angle curve, barrel speed and complete run-down |
| Escapement compatibility | Selected escapement demand and measured operating envelope |
| Rate stability | Timing/amplitude tests across reserve, positions and temperature |
| Chronograph interaction | Matched off/on and transient tests |
| Gear manufacturability | Tooth geometry, process capability, inspection and tolerance evidence |
| Structural feasibility | Controlled envelope, bearing loads, bridge support and deflection |
| Serviceability | Assembly/disassembly, lubrication, adjustment and replacement procedure |
| Reliability | Endurance, wear, shock and repeatability data |
| Supply risk | Traceable parts/material/process availability and alternatives |

No weighted score is permitted until the criteria weights and decision authority are explicitly approved. No architecture winner is selected in WP-94 Rev 0.1.

## 12. Current gap register

| ID | Missing evidence / decision | Responsible next action | Blocks |
|---|---|---|---|
| E94-01 | Target movement envelope and datum scheme | Controlled family/package interface brief | Geometry comparison |
| E94-02 | Candidate barrel/mainspring data | Define specimen/data acquisition plan | Reserve feasibility |
| E94-03 | Torque-angle curve and usable turns | Calibrated measurement or traceable supplier data | Energy budget |
| E94-04 | Barrel output speed relationship | Direct encoder measurement / controlled design | Kinematic closure |
| E94-05 | Going-train candidate data mapping | Reconcile WP-75/76 candidate records with WP-25 schema | Exact ratio comparison |
| E94-06 | Escapement family and event convention | Continue WP-80 through WP-87 evidence gates | Escape-wheel speed |
| E94-07 | Balance inertia and hairspring stiffness | Measurement or verified component data | Oscillator design |
| E94-08 | Escapement demand across reserve states | Instrumented test plan and prototype | Energy matching |
| E94-09 | Bearing/pivot and mesh losses | Component testing and tolerance model | Realistic power budget |
| E94-10 | Chronograph incremental load | Instrumented chronograph subsystem rig | Integrated reserve/rate |
| E94-11 | Calendar load and changeover | Calendar subsystem rig | Integrated reserve/rate |
| E94-12 | Manufacturing/process capability | Process and supplier evidence after design basis | Prototype readiness |

## 13. Work sequence and decision gates

**G94-A — Input provenance:** all candidate inputs are traceable; assumptions and missing values are explicit.

**G94-B — Kinematic closure:** each candidate has a unique exact-rational path for all required outputs; escapement event convention is explicit.

**G94-C — Barrel characterization:** candidate spring/barrel has measured torque-angle and usable-run data with uncertainty.

**G94-D — Energy feasibility:** supplied and required torque/speed are compared at matched interfaces over the complete intended reserve envelope.

**G94-E — Oscillator/escapement feasibility:** measured amplitude, rate, beat error and operating behavior meet approved limits across reserve states.

**G94-F — Architecture trade review:** candidates compared on common evidence, package, manufacturing, service and reliability criteria; human engineering authority records selection or rejects all candidates.

No gate passes merely because a script executes or a table is complete.

## 14. Immediate next action — WP-95

**WP-95 — C-01 Barrel/Mainspring Measurement and Data Acquisition Plan**

WP-95 should:
1. identify the exact measurements required to characterize a candidate barrel/mainspring;
2. define torque-angle and barrel-speed measurement boundaries;
3. specify instrumentation, calibration, sampling and uncertainty requirements;
4. define specimen handling and repeatability protocol;
5. define the data schema and calculation checks;
6. establish how the measured curve feeds the WP-28/WP-94 reserve-state energy model;
7. keep candidate supplier data distinct from measured physical results.

WP-95 must not pick or buy a spring/barrel. If no physical candidate is available, it should define the acquisition criteria and a safe, non-destructive measurement approach before any specimen is obtained.

## 15. Release boundary

WP-94 is an analysis and trade-study framework. It does not authorize:
- selection or freeze of a barrel, mainspring, train, escapement, balance or hairspring;
- a final tooth schedule or movement envelope;
- conversion of provisional CAD into manufacturing drawings;
- purchase of donor movements, springs, tools, equipment or paid services;
- supplier contact, quote requests or commitments;
- fabrication, machining, assembly or destructive testing;
- merge, deployment or product claims.

Any expenditure, external contact, procurement, fabrication or design release requires separate explicit human approval.

## 16. Disposition

WP-94 establishes the candidate architecture set, common energy-accounting boundaries, exact-rational kinematic requirements, measurement inputs, comparison criteria and next data-acquisition work package.

**No barrel, going-train topology, escapement, balance or hairspring is selected. No C-01 energy feasibility result is claimed. The 60–70 hour reserve remains aspirational.**

The next engineering step is WP-95: define how to obtain trustworthy physical barrel/mainspring data so the movement can be designed from measured energy rather than guessed dimensions or nominal marketing values.
