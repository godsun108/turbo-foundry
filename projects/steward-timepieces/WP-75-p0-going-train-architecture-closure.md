# WP-75 — P0 Going-Train Architecture Closure

**Document ID:** C01-WP-75  
**Revision:** 0.1  
**Status:** Functional kinematic baseline; physical train and ratios remain open  
**Program:** STEWARD C-01  
**Predecessors:** WP-09, WP-10, WP-13, WP-20, WP-69, WP-71, WP-72R, WP-73, WP-74  
**Next gate:** source-backed P0 train schedule, escapement interface closure, and controlled geometry inputs

## 1. Purpose

Reconcile the existing C-01 going-train and escapement definitions into one explicit P0 kinematic architecture record. Establish the complete functional power path, distinguish the timekeeping train from complication branches, identify the equations and measurements required to close the train, and prevent illustrative subsystem candidates from becoming accidental design authority.

WP-75 is a topology and evidence-control package. It does not select tooth counts, gear ratios, barrel geometry, wheel diameters, arbor coordinates, escapement architecture, or a physical layout.

## 2. Controlling authorities and reconciliation

- **WP-09** controls the balance/escapement engineering basis. Its nominal 4 Hz oscillator frequency is a project target. Balance inertia, hairspring stiffness, escapement type, escape-wheel geometry, impulse demand, and acceptance limits remain open.
- **WP-10** controls going-train kinematics and energy-transmission methods. Its functional path is mainspring/barrel → center wheel/intermediate train → fourth wheel/seconds output → escape wheel → pallet fork → balance oscillator. It explicitly leaves wheel counts, modules, tooth form, torque curve, efficiency, and actual train topology open.
- **WP-13** controls complete-movement integration and common-boundary energy accounting. Complication loads must be measured separately and without double counting.
- **WP-20** controls the integrated functional layout. Normalized dial zones and local concept coordinates are not physical movement coordinates.
- **WP-69** is an illustrative chronograph counter-train candidate. Its assumed 1 rpm source is not an approved fourth-wheel speed or a P0 timekeeping-train input.
- **WP-71/72R** provide staged gear-profile and sampled planform work for the WP-69 candidate meshes. They do not close the P0 going train, establish continuous-phase proof, or validate three-dimensional clearance.
- **WP-74** controls the P0 functional interface register and geometry-release boundaries.

If an earlier document or calculation conflicts with this reconciliation, do not silently overwrite it. Record the discrepancy and resolve it through a controlled revision of the owning work package.

## 3. P0 functional power path

The P0 path is represented as these functional stages:

1. Mainspring and barrel store and deliver energy.
2. The barrel output drives the center/intermediate going train.
3. The going train establishes the required wheel speeds and delivers drive to the fourth-wheel/seconds output and escape wheel.
4. The escape wheel and pallet fork provide the release, locking, and impulse interaction.
5. The balance/hairspring provides the oscillating timebase and regulates release.

The exact physical number and order of intermediate wheels, compound arbors, and take-off locations are not frozen by this functional description. A role in the graph is not a claim that a role maps to one separate physical part.

The machine-readable baseline is `data/c01-wp75-p0-going-train-graph.json`. Its open edges intentionally have no numeric ratios or physical coordinates.

## 4. Frequency and ratio closure

WP-09's 4 Hz target means:
- 4 complete balance oscillations per second;
- 8 beats per second;
- 0.250 s nominal full-oscillation period;
- 0.125 s nominal beat interval.

These are derived from the project target. They do **not** determine escape-wheel speed until the escapement architecture and its advance convention are selected. For example, a one-tooth-per-beat convention would imply eight tooth advances per second, but WP-75 does not assume that convention or select an escape-wheel tooth count.

For each proposed gear mesh, record driver and driven identities, integer tooth counts, module/tooth system, direction, ratio, center distance, and source evidence. For each compound arbor, explicitly identify every rigidly coupled wheel or pinion. The product of stage ratios must close from the measured barrel/arbor behavior to the selected escapement and all required display outputs.

For a simple external gear pair, the ideal speed-ratio magnitude is driver teeth divided by driven teeth, and direction reverses. Compound-train ratios are products of their stage ratios. These are ideal kinematic relations only; they do not establish torque capacity, efficiency, contact quality, strength, or service life.

No ratio is released until the complete path closes against:
- the selected escapement's required operating cadence;
- the approved running-seconds and time-display conventions;
- the selected calendar drive convention and indexing event;
- the actual barrel operating range and usable wind state;
- any measured load and energy requirements.

## 5. Keep the complication branches separate

The following interfaces are required in the integrated movement but are not yet assigned a physical take-off arbor by WP-75:

- hour/minute display;
- continuous running seconds;
- weekday/date/month calendar drive;
- chronograph coupling and counter train.

The chronograph branch must remain downstream of its approved coupling/control architecture. WP-69's continuous counter ratios cannot be copied into the P0 going train without verifying its source arbor speed, display convention, clutch state, reset/control behavior, geometry, and incremental load.

Calendar and chronograph loads are system-level energy consumers. They must be measured at compatible boundaries and operating intervals under WP-10/WP-13. Do not treat a kinematic branch as proof that sufficient torque or energy exists.

## 6. Architecture decisions and missing inputs

The following remain open and are explicit blockers to a dimensioned P0 gear train:

| Decision/input | Required evidence |
|---|---|
| Barrel and mainspring | Controlled component data; measured torque-angle curve; usable angular range and energy |
| Barrel output behavior | Arbor speed/rotation relationship across the usable wind range; bridle/slip behavior |
| Going-train topology | Complete source-to-output graph; compound arbor assignments; trade study and review |
| Escapement | WP-09 architecture trade study; selected event convention; escape-wheel/pallet geometry |
| Oscillator | Measured or supplier-confirmed balance inertia and hairspring stiffness |
| Target outputs | Approved display cadence and take-off requirements for seconds, minutes/hours, and calendar |
| Gear system | Tooth counts, module/equivalent size, pressure angle, profile, material, face width, tolerance and lubrication basis |
| Package | Approved XY and axial datums, envelope, bearing/pivot positions and bridge support |
| Loads and losses | Measured or bounded torque, friction, escapement demand and complication increments |

A missing input is an open decision, not permission to use a typical watch value as a project fact.

## 7. Energy and torque closure

Kinematic closure is necessary but insufficient. For each candidate train, WP-10's energy boundary discipline applies:

- identify the barrel input measurement plane;
- identify each output/load measurement plane;
- record torque, angular speed, time interval, operating state and uncertainty;
- separate mesh, pivot, barrel, escapement, chronograph and calendar losses;
- avoid summing overlapping measurements;
- characterize the barrel over the approved usable wind range;
- evaluate low-reserve behavior as well as full-wind operation.

No efficiency, torque margin, reserve, amplitude, or rate result is claimed by WP-75.

## 8. Required verification sequence

**G75-A — Functional topology:** all functional nodes and interfaces are represented; source/target ownership and open decisions are explicit.

**G75-B — Kinematic closure:** measured or approved input speeds and selected escapement/display conventions are available; all train branches close using exact ratios; compound arbor assignments and rotational directions are checked.

**G75-C — Geometry readiness:** gear tooth system, source profiles, center distances, arbor coordinates, bearings, axial datums, and package envelope have traceable evidence.

**G75-D — Digital P0 assembly:** complete CAD assembly passes mesh/contact, full-cycle interference, radial/axial clearance, tolerance, support, and assembly/service-access checks.

**G75-E — Physical prototype readiness:** controlled drawings, BOM, inspection plan, assembly/lubrication instructions, fixture and acceptance criteria are reviewed and separately authorized for fabrication.

A passing schema validator proves only that the data record is structurally coherent. It does not pass any mechanical gate.

## 9. Immediate next actions

1. Obtain and reconcile the WP-10 calculation model and the WP-09 oscillator/escapement model with this graph.
2. Decide whether the first P0 demonstrator uses a manual-wind test configuration, without changing C-01's automatic-winding requirement.
3. Establish the barrel and escapement source data needed to solve the train.
4. Develop candidate train topologies with explicit alternatives and trade criteria before choosing a wheel schedule.
5. Promote only evidence-backed ratios and coordinates into WP-74's interface register and the dimensioned CAD assembly.

## 10. Release boundary

WP-75 does not authorize component selection, supplier contact, purchases, external spend, fabrication, manufacturing release, architecture freeze, merge, or deployment. PR #54 remains a draft engineering branch; this work package is proposed for review.

**Success criterion:** one traceable P0 power-path architecture whose complete kinematic and energy requirements can be solved and verified without borrowing assumptions from the chronograph branch or inventing physical dimensions.
