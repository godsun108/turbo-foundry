# WP-95 — C-01 Barrel/Mainspring Measurement and Data Acquisition Plan

- **Document ID:** SEB-C01-WP-95
- **Revision:** 0.1
- **Status:** Measurement planning proposal; no specimen, instrument, operating limit, or test method approved for execution
- **Program:** STEWARD C-01
- **Branch:** `steward/c01-wp79-calendar-drive-correction-contract-v1`
- **Predecessors:** WP-27, WP-28, WP-66, WP-93 and WP-94
- **Decision boundary:** Measurement definition only. No procurement, supplier contact, specimen acquisition, spring handling, disassembly, powered test, or physical test is authorized.

## 1. Objective

Define a traceable, repeatable and safe method for obtaining the physical data needed to evaluate a candidate mainspring/barrel against C-01's energy and escapement requirements.

The primary outputs are:
1. a torque-versus-angular-state record for loading and unloading, where safely measurable;
2. usable angular travel and operating endpoints supported by approved engineering evidence;
3. barrel output torque and speed records at named interfaces under declared loads;
4. reserve-state linkage to measured amplitude, rate and beat error when a representative movement exists;
5. repeatability, calibration and uncertainty records; and
6. immutable raw data plus reproducible derived energy calculations.

This plan does not establish that a particular spring is safe, suitable, available, or capable of meeting the aspirational 60–70 hour reserve.

## 2. Authority and relationship to existing work

- **WP-27** remains the calculation authority for torque-angle integration, usable energy, winding capture, and same-boundary energy accounting.
- **WP-28** remains the interface authority for barrel-to-escapement torque/speed matching and reserve-state amplitude/rate correlation.
- **WP-66** remains the instrumented test-system architecture for barrel, going-train and timing observations.
- **WP-94** defines the architecture/energy feasibility questions and unresolved data gaps.
- **WP-95** adds the specimen-level acquisition procedure, record schema, quality controls and release gates. It does not supersede those packages.

A measured barrel torque-angle curve alone cannot prove escapement adequacy. A measured energy integral alone cannot prove sufficient torque at the low-wind operating state. Both energy and interface torque/speed must be evaluated.

## 3. Measurement objectives and boundaries

### 3.1 Static or quasi-static spring characterization

For an identified spring/barrel assembly, characterize:
- angular state with a declared zero datum and positive direction;
- torque as a function of angular state;
- loading and unloading branches separately when both are approved and safely measurable;
- usable angular travel within independently approved limits;
- hysteresis and cycle-to-cycle variation;
- any observed slipping-bridle behavior, without deliberately forcing slip absent a separate approved method;
- temperature and conditioning history; and
- specimen condition before and after the measurement.

Torque-angle data must be measured at the actual declared spring/barrel interface. Fixture torque, sensor reaction torque and inferred spring torque must be distinguished.

### 3.2 Dynamic barrel output characterization

Where an intact, approved assembly can be operated in a controlled fixture, record synchronized:
- barrel/arbor output torque;
- angular position or speed;
- timebase and event markers;
- fixture configuration and parasitic-load characterization;
- temperature; and
- operating/load state.

Torque and speed must refer to the same physical shaft plane, axis, direction, time interval and configuration before calculating instantaneous power (P(t)=\tau(t)\omega(t)).

### 3.3 System-level reserve-state characterization

Only after an approved representative movement exists, pair source-side measurements with:
- reserve-state identifier and elapsed time from a documented full-wind condition;
- measured amplitude, rate and beat error;
- chronograph stopped/running state;
- calendar event state;
- orientation and temperature; and
- movement, lubrication and test-procedure revisions.

A set of reserve-state samples does not establish a continuous reserve curve. Remaining hours must not be interpolated or extrapolated as measured performance.

## 4. Specimen identity, condition and chain of custody

Before any physical measurement is authorized, assign a unique specimen ID and record:
- manufacturer/source and exact part designation, if known;
- movement/calibre and variant evidence, if applicable;
- lot, serial or traceable source reference, if present;
- whether the spring is loose, cased in a barrel, or installed in a movement;
- known service, lubrication, storage and operating history;
- photographs of all accessible sides and identifying marks;
- visible condition, corrosion, deformation, contamination or damage;
- date/time received, custodian and each transfer; and
- all deviations, incidents and handling restrictions.

Do not infer identity from visual resemblance. Unknown identity remains unknown.

The initial inspection is non-invasive. No cleaning, lubrication change, opening of a sealed assembly, spring removal, manual unwinding, clamping, straightening, cutting, polishing, or other alteration is permitted under this document. Such actions require a separate hazard review and explicit authorization.

## 5. Safety and stop-work controls

A mainspring and barrel can store hazardous mechanical energy. A spring can release suddenly, eject components, cut or puncture skin, damage instruments, or cause eye injury.

**No person should attempt to restrain, unwind, remove, open, or test a charged spring/barrel based only on this written plan.** Execution requires a competent horological/mechanical test lead, a task-specific risk assessment, appropriate guarding and containment, a reviewed fixture, and an approved procedure appropriate to the actual specimen.

Stop work and quarantine the specimen if:
- identity or stored-energy state is uncertain;
- the assembly is damaged, corroded, distorted or unexpectedly loaded;
- guarding, containment, fixture retention or interlocks are absent or compromised;
- the fixture slips, binds, deflects, vibrates or produces unexplained loads;
- a sensor saturates, loses calibration validity, detaches or produces implausible data;
- the specimen, fixture or instrument moves unexpectedly;
- abnormal sound, debris, temperature rise or sudden torque change occurs;
- the method would require unapproved disassembly or forced bridle slip; or
- any operator is uncertain about safe control of the stored energy.

On stop-work, do not improvise a release or recovery maneuver. Keep clear, maintain the established exclusion boundary, and have the responsible competent lead determine the safe disposition.

## 6. Instrumentation classes and selection criteria

No instrument model or purchase is selected. The approved test design may require:

| Instrument class | Measurand | Selection evidence required |
|---|---|---|
| Calibrated low-range torque transducer or torque measurement fixture | Torque | Range, resolution, linearity, hysteresis, repeatability, overload capacity, calibration and loading effect |
| Angular encoder or calibrated rotary position sensor | Angular state | Resolution, accuracy, datum repeatability, backlash and alignment |
| Rotational speed sensor / encoder | Speed | Range, resolution, bandwidth, timing and mounting influence |
| Synchronized data acquisition system | Time-series channels | Channel synchronization, sampling, anti-aliasing, timestamp integrity and data-loss detection |
| Temperature sensor | Local temperature | Range, calibration, placement and response |
| Timing instrument | Amplitude, rate and beat error | Method, lift-angle setting authority, calibration/status and repeatability |
| Reference clock | Timebase | Traceability, offset/drift characterization and synchronization method |
| Guarded fixture and containment | Safe specimen support | Engineering review, retention, stiffness, parasitic torque and safe access assessment |

Instrument selection must be driven by the unknown expected measurement range only after a safe, non-invasive preliminary assessment. Do not choose a sensor range by inventing a nominal spring torque. Sensor resolution and uncertainty must be small enough relative to the approved decision thresholds; otherwise the measurement is not decision-capable.

## 7. Calibration, metrological traceability and uncertainty

Before test execution, each measurement channel must have:
- unique channel and instrument IDs;
- current calibration evidence traceable to an appropriate reference;
- calibration range covering the intended measurement range;
- stated accuracy, resolution, linearity and repeatability;
- zero and span verification procedure;
- calibration due date and as-found/as-left status where applicable;
- fixture alignment and parasitic-load assessment;
- environmental conditions and sensor mounting description; and
- uncertainty budget and decision rule.

The uncertainty budget should consider, as applicable:
- calibration uncertainty;
- sensor resolution and quantization;
- zero drift and thermal drift;
- linearity and hysteresis;
- repeatability and specimen variability;
- angular datum, encoder resolution and backlash;
- torque-axis alignment and fixture compliance;
- fixture friction and parasitic torque;
- time synchronization and channel phase delay;
- sampling, filtering and numerical integration;
- temperature measurement and stability; and
- operator/setup effects.

Report standard uncertainty components, combination method, coverage factor and expanded uncertainty with units. State correlations where relevant. Do not report more significant digits than the uncertainty supports.

For energy (E=\int\tau(\theta)d\theta), uncertainty must account for both torque and angular measurement, sample spacing, interpolation/integration method and covariance where known. A numeric uncertainty must not be fabricated before actual instrument and specimen data exist.

## 8. Sampling, synchronization and repeatability

Separate quasi-static torque-angle acquisition from dynamic running tests. Determine sampling rate and bandwidth from the fastest event and frequency content relevant to the test. The Nyquist condition is only a theoretical lower bound; anti-alias filter behavior, sensor response, phase delay and event capture must be justified.

For each approved condition:
1. document the fixture and instrument setup before loading the specimen;
2. verify channel identity, units, direction, zero and timebase;
3. verify calibration status and environmental conditions;
4. record a baseline and any fixture-only characterization required by the method;
5. execute only the approved measurement sequence;
6. retain every repeat as a separate trial;
7. document stabilization/conditioning and rest intervals;
8. record anomalies and deviations at the time they occur; and
9. inspect and photograph the specimen after the test without altering it.

The number of repeats and acceptance limits must be set in the approved test procedure based on expected variability and the intended decision. WP-95 does not invent a repeat count or tolerance. Loading and unloading data must remain separate series; do not concatenate them into a fictitious single-valued curve.

## 9. Raw-data and metadata schema

Preserve native instrument files unchanged. In addition, a normalized long-form CSV may use the following fields:

| Field | Type / unit | Meaning |
|---|---|---|
| campaign_id | string | Measurement campaign |
| specimen_id | string | Physical specimen identity |
| trial_id | string | Unique repeat |
| channel_id | string | Instrument channel |
| timestamp_utc | ISO-8601 | Native or traceably corrected timestamp |
| sample_index | integer | Original sample sequence |
| angle_rad | rad | Angular position, if measured |
| torque_nm | N·m | Measured torque |
| speed_rad_s | rad/s | Measured angular speed |
| temperature_c | °C | Local measured temperature |
| direction | controlled text | Loading, unloading, or rotation direction |
| state_id | string | Declared operating state |
| boundary_id | string | Physical measurement plane |
| value_status | controlled text | MEASURED, SUPPLIER, ASSUMED, or CALCULATED |
| quality_flag | controlled text | Valid, clipped, missing, suspect, excluded, etc. |
| source_file_sha256 | string | Digest of immutable source file |

Fields not measured remain blank/null, not zero. Units are mandatory and must not be inferred from column names alone.

A companion metadata manifest must record schema version, specimen identity, movement/fixture/procedure revisions, operator, date/time, location, instrument IDs, calibration references, channel ranges, sampling settings, timebase, environmental conditions, boundary definitions, sign conventions, raw-file names and digests, processing software/version, exclusions, deviations and approvals.

The native export remains the primary raw record. Normalization, resampling, filtering, synchronization correction, integration and plotting create derived artifacts linked to the native source and must never overwrite it.

## 10. Sign conventions and data-state discipline

- Define positive rotation direction from a named viewing direction and physical datum.
- Define torque sign as resisting or driving torque at each named interface.
- Preserve the instrument's native sign and store any transformed sign as a derived field with an explicit transform.
- Use radians for all energy integration; degree inputs require a documented conversion.
- Use N·m for torque, rad/s for angular speed, joules for energy and watts for power.
- Store loading and unloading branches separately.
- Distinguish commanded motion from measured motion.
- Distinguish a sensor's direct measurand from a calculated proxy.

Every engineering value must be tagged:
- **MEASURED:** physically observed with specimen, instrument, calibration, method and uncertainty traceability.
- **SUPPLIER:** externally supplied data with exact source, part/version and revision.
- **ASSUMED:** explicit provisional input with rationale and owner.
- **CALCULATED:** derived from identified inputs, equations, software/version and processing record.

A calculated value does not become measured merely because its inputs are measured. Supplier data must not be relabeled as measured C-01 hardware.

## 11. Derived calculations and validation checks

### 11.1 Torque-angle integration

For one monotonic angular branch over approved endpoints:

\[
E=\int_{\theta_1}^{\theta_2}\tau(\theta)\,d\theta
\]

For sampled data, WP-27's trapezoidal method applies:

\[
E\approx\sum_{i=1}^{N-1}\frac{\tau_i+\tau_{i+1}}{2}(\theta_{i+1}-\theta_i)
\]

Reject duplicate or non-monotonic angles, missing units, unapproved endpoints, extrapolation beyond measured samples, mixed specimen IDs, mixed directions and unreviewed outliers. Preserve signed torque; any physical interpretation of negative values requires review.

### 11.2 Hysteresis and repeatability

Compare loading and unloading curves only over their common measured angular domain. Report the difference as a function of angle and, where justified, the enclosed loop work. Do not collapse hysteresis into one averaged curve unless an approved model explicitly requires it.

Compare repeated trials at matched conditions. Report individual curves, mean/dispersion summaries and uncertainty; do not conceal a poor repeat behind an average.

### 11.3 Running power

For synchronized torque and speed at the same shaft plane:

\[
P(t)=\tau(t)\omega(t)
\]

If speed is supplied in rpm, convert using \(\omega=2\pi n/60\). Integrate power only over a declared interval and state whether the result is signed shaft work or positive delivered work. Check time alignment and phase delay before multiplying channels.

### 11.4 Reserve-state matching

Map each measured barrel state to the corresponding WP-28 reserve-state record using specimen/movement ID, state ID, elapsed time, boundary and test configuration. Compare supplied torque/speed with required torque/speed only at a common physical interface and under matched conditions. Record torque margin and power margin separately. Do not infer balance amplitude from power.

### 11.5 Data validation checks

The processing pipeline must test:
- schema/version and required metadata completeness;
- unique specimen, campaign, trial and channel identities;
- monotonic timestamps and sample indices;
- unit validity and finite numeric values;
- angle monotonicity within a branch;
- sensor range, saturation and dropped-sample flags;
- synchronized timebase and channel delay;
- valid calibration state;
- endpoint inclusion within measured data;
- no extrapolation;
- no double-counting of overlapping energy boundaries;
- source digest and derived-file provenance; and
- explicit disposition of excluded samples.

Synthetic fixtures may verify software behavior, but must never be presented as physical spring data.

## 12. Interface to WP-27, WP-28 and WP-94

| WP-95 output | Downstream use | Limitation |
|---|---|---|
| Torque-angle samples | WP-27 usable-energy integration | Valid only over measured, approved endpoints |
| Loading/unloading comparison | WP-27 spring behavior and hysteresis context | Does not alone establish fatigue life |
| Barrel torque and speed | WP-27 shaft power; WP-28 interface matching | Must share physical plane and timebase |
| Reserve-state measurements | WP-28 torque/speed and amplitude/rate correlation | No extrapolation beyond measured states |
| Chronograph paired trials | WP-27 incremental energy; WP-28 amplitude/rate changes | Must be matched in state, interval and boundary |
| Uncertainty and repeatability | WP-94 architecture trade study and decision quality | No architecture selected automatically |
| Specimen/source metadata | Evidence register and traceability | Identity cannot be inferred from appearance |

WP-27's energy estimator must be populated only with values carrying source IDs and evidence status. WP-28's escapement matching requires measured torque/speed at the relevant common interface and independent timing observations. The aspirational reserve target remains unvalidated until a representative complete movement passes an approved run-down test.

## 13. Required deliverables before a physical campaign

A future campaign package must contain:
1. approved specimen identity and condition record;
2. task-specific hazard analysis and competent test-lead approval;
3. approved guarded fixture drawing and parasitic-load characterization;
4. approved test procedure and stop-work criteria;
5. instrument/channel register and calibration evidence;
6. sampling, synchronization and environmental-control plan;
7. uncertainty budget and decision rule;
8. raw-data schema and immutable storage plan;
9. processing script/version and synthetic regression tests;
10. test report template, deviation log and review signatures.

If no physical candidate is available, the next legitimate output is a candidate acquisition specification: required identity evidence, dimensional/documentary data, accessible interfaces, condition/history records and willingness to provide traceable torque-angle or component test data. This is not authorization to contact suppliers or acquire a specimen.

## 14. Open gaps and gates

| Gap | Required closure evidence |
|---|---|
| E95-01: no physical specimen identified | Approved specimen identity/source record |
| E95-02: safe operating endpoints unknown | Spring/barrel stress and escapement operating-limit rationale |
| E95-03: torque range unknown | Safe preliminary assessment and approved instrument range |
| E95-04: fixture parasitic torque unknown | Fixture characterization and correction/uncertainty method |
| E95-05: instrument capability unknown | Channel register, calibration and uncertainty budget |
| E95-06: dynamic bandwidth unknown | Event/frequency analysis and acquisition validation |
| E95-07: specimen condition/history unknown | Chain-of-custody and condition dossier |
| E95-08: repeatability threshold unknown | Approved test-specific decision rule |
| E95-09: movement reserve-state mapping unavailable | Representative instrumented movement and matched procedure |
| E95-10: data pipeline not yet validated on physical records | Raw-to-derived traceability and independent calculation check |

**Gate G95-A — Specimen readiness:** identity, condition, custody and stored-energy state reviewed.

**Gate G95-B — Safety readiness:** competent lead, task-specific hazard review, guarding, containment and stop-work plan approved.

**Gate G95-C — Metrology readiness:** instruments, calibration, fixture, synchronization, sampling and uncertainty accepted.

**Gate G95-D — Data readiness:** schema, immutable raw storage, provenance and processing checks validated.

**Gate G95-E — Measurement acceptance:** repeatability, uncertainty, anomalies and exclusions reviewed; no unsupported extrapolation.

**Gate G95-F — Model handoff:** WP-27/WP-28 inputs mapped with evidence status, boundary and configuration traceability.

Passing a gate requires documented human review. No automated checklist authorizes physical handling or test execution.

## 15. Explicit non-authorizations

WP-95 does not authorize:
- purchasing or borrowing instruments, tools, springs, barrels or donor movements;
- contacting Omega, suppliers, repairers or laboratories;
- acquiring, opening, winding, unwinding, restraining or disassembling a charged spring/barrel;
- cleaning, lubricating, altering or destructively testing a specimen;
- choosing a spring, barrel, bridle, torque limit, winding ratio or operating endpoint;
- selecting a going train, escapement or balance;
- freezing dimensions or releasing manufacturing CAD/drawings;
- fabrication, assembly, deployment or merge.

Each requires a separate, explicit approval and an appropriate engineering/safety review.

## 16. Disposition and next step

WP-95 defines the evidence needed to turn the existing barrel energy equations and instrumented-system concept into a traceable physical measurement campaign. It intentionally leaves all physical ranges, limits, specimen choices and acceptance thresholds open until they can be supported by evidence.

The next engineering step should be a **WP-95 review and data-schema implementation check**: compare this protocol against the existing WP-27/WP-66 software interfaces, identify any field mismatches, and add synthetic-only schema validation tests if useful. Physical testing remains blocked until G95-A through G95-D are independently approved.
