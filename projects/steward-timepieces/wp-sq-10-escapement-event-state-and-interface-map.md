# WP-SQ-10 — Escapement Event-State and Interface Map

- **Document ID:** SEB-C01-WP-SQ-10
- **Revision:** 0.1
- **Project:** STEWARD C-01
- **Branch:** `steward/c-01-movement-foundation`
- **Status:** Functional event mapping; no escapement geometry or event count approved
- **Dependencies:** WP-09, WP-25, WP-28, WP-SQ-08 and WP-SQ-09
- **Purpose:** Define the mechanical events and interfaces that must be resolved before escapement geometry and final-stage gear synthesis.

## 1. Purpose

WP-SQ-09 retained the conventional Swiss lever as the reference baseline and the Co-Axial family as the principal challenger. WP-SQ-10 translates that comparison into explicit event sequences and mechanical interfaces.

The goal is to prevent a common engineering error: treating release, escape-wheel advancement, impulse, locking and balance beats as though they were the same event. They are related, but they are not interchangeable.

This document is a functional state map, not a dimensioned escapement design, dynamic simulation or validated event counter.

## 2. Controlled timing vocabulary

| Term | Meaning in this package | Must not be confused with |
|---|---|---|
| Complete balance cycle | One full oscillation returning to the same phase and direction | One beat |
| Beat / half-oscillation | One half of a complete balance cycle | One complete cycle |
| Unlock / release | The pallet/fork action that frees a locked wheel element | Impulse |
| Wheel advancement | Angular movement of an escape-wheel element after release | A complete wheel revolution |
| Impulse | Energy transfer to the balance through the architecture's impulse surfaces | Every contact or every lock event |
| Lock | Arrest of a wheel element at its locking surface | A balance reversal |
| Drop / fall | Controlled wheel movement from the end of impulse to the next locking surface | A balance cycle |
| Banking | Limitation of lever/fork travel at a defined stop | Locking at the escape wheel |
| Safety action | Geometry preventing unintended unlocking or disengagement | A generic shock rating |

A valid event register must identify the moving component, contact pair, event trigger, resulting state and whether the event advances a wheel. Only then can events be counted for kinematics.

## 3. Reference A — conventional Swiss lever functional sequence

The following is a high-level sequence for a conventional detached lever comparison architecture. It is not a substitute for the exact entry/exit pallet geometry, fork geometry, roller geometry, or the selected variant's technical drawing.

| State | Functional condition | Trigger / transition | Mechanical result | Measurement / verification |
|---|---|---|---|---|
| L0 — Locked rest | Escape-wheel tooth held at a pallet locking face; fork is at its bank | Balance impulse pin approaches fork | Train remains arrested until release | Lock depth, draw, banking position, static stability |
| L1 — Unlock initiation | Impulse pin engages fork horns | Balance reaches the unlocking portion of its swing | Fork begins to rotate and withdraws the locking pallet | Unlock angle, impulse-pin/fork clearance, required torque |
| L2 — Release | Escape-wheel tooth clears the locking face | Locking overlap is removed | Escape wheel is released by going-train torque | Release timing, release force, contact and rebound |
| L3 — Wheel advancement / impulse | Escape-wheel tooth engages the active pallet impulse face | Wheel rotates into the impulse contact | Energy passes through pallet and fork to the balance impulse pin | Wheel advance, impulse duration, contact path, torque and energy |
| L4 — Impulse termination | Tooth leaves the impulse face | End of the active impulse surface | Wheel continues through its controlled free movement | Drop distance/angle and residual kinetic behavior |
| L5 — Opposite lock | Next tooth is arrested by the opposite pallet | Wheel reaches the next locking surface | Train is arrested again; fork reaches its stable bank | Opposite lock, draw, banking and rebound |
| L6 — Detached balance arc | Balance continues its swing without sustained pallet impulse contact | Balance moves away from the impulse interface | Oscillator completes the remainder of its arc | Clearance, safety-roller and guard-pin behavior |
| L7 — Return / next unlock | Balance returns and engages the fork for the next event | Opposite half-cycle reaches the unlocking region | Sequence repeats with the other pallet | Repeatability, symmetry/asymmetry and beat error |

### 3.1 Swiss lever event-count hypothesis

For the conventional comparison case in WP-SQ-08:
- two wheel-advancement events are provisionally associated with each complete balance cycle;
- one tooth is provisionally advanced per event;
- the corresponding event count per escape-wheel revolution is the wheel tooth count, if that one-tooth convention is confirmed by the actual geometry.

At the 4 Hz target this produces eight comparison events per second. This remains a conditional kinematic convention until the actual escapement variant and tooth sequence are specified and reviewed.

The event sequence must be checked for any special geometry, double impulse, safety action or variant that changes the count. Do not treat this comparison convention as a measured C-01 result.

## 4. Reference B — Co-Axial family functional sequence

The Co-Axial family is not represented as a conventional Swiss lever with different pallet shapes. It uses a distinct escape-wheel and lever arrangement. A representative Co-Axial description identifies separate locking and impulse interactions and describes one direction of impulse as indirect through the lever and the other as direct from an escape-wheel tooth to the balance impulse jewel.

Because specific Co-Axial implementations differ, this map uses functional roles rather than assigning proprietary dimensions or a universal tooth/event count.

| State | Functional condition | Trigger / transition | Mechanical result | Measurement / verification |
|---|---|---|---|---|
| C0 — Locked state A | One escape-wheel locking element is held by its corresponding lever pallet | Balance reaches the relevant unlocking phase | Wheel train remains arrested | Identify wheel, pallet, lock face and stable state |
| C1 — Unlock A | Balance impulse/roller interface acts on lever | Fork/lever moves clear of the active locking contact | Relevant wheel element is released | Lever travel, release force, contact and safety |
| C2 — Wheel advance A | Released wheel element advances under train torque | Locking contact is cleared | One or more wheel elements move through their defined path | Identify each wheel's angular displacement and event count |
| C3 — Impulse path A | Selected wheel/impulse interface transfers energy to the balance, directly or through the lever according to the chosen implementation | Impulse surfaces engage | Balance receives energy | Identify exact impulse path, contact direction, duration and work |
| C4 — Re-lock A | Locking element reaches the next arrest surface | Wheel reaches its designed stop | Train is arrested | Lock depth, draw/safety equivalent, rebound |
| C5 — Opposite-direction sequence | The alternate locking/impulse path becomes active | Balance returns through the other half-cycle | Other wheel/pallet/impulse interaction is executed | Separate event map for the opposite direction |
| C6 — Detached balance arc | Balance continues its free portion of travel | Impulse contact ends | Oscillator completes its arc | Clearances, safety and amplitude |
| C7 — Return / next event | Balance reaches the next engagement phase | Opposite half-cycle completes | Sequence repeats | Repeatability and event synchronization |

### 4.1 Mandatory Co-Axial decomposition

Before calculating speed or ratio, the selected implementation must identify:
1. Every escape wheel and its arbor.
2. Every locking surface and corresponding pallet.
3. Every impulse surface and its recipient.
4. Which wheel advances during each half-cycle.
5. Whether any wheel advances during both directions or only one.
6. Number of discrete advancement events per complete balance cycle.
7. Number of corresponding advancement events per revolution of each wheel.
8. Any compound or coaxial relationship between wheel arbors.
9. Safety and banking behavior.
10. Lubrication locations and permitted lubricant conditions.

The term “Co-Axial” alone is not enough to fill these fields. A named family is not a complete kinematic definition.

## 5. Architecture interface register

| Interface ID | From | To | Required definition | Current status |
|---|---|---|---|---|
| ESC-IF-01 | Final going-train arbor | Escape-wheel input | Shaft speed, torque, gear mesh and direction | Open |
| ESC-IF-02 | Escape wheel | Locking pallet / lever | Lock surface, contact normal, depth and release path | Open |
| ESC-IF-03 | Escape wheel | Impulse surface | Contact geometry, impulse direction, duration and event count | Open |
| ESC-IF-04 | Lever / fork | Balance roller / impulse jewel | Engagement geometry, clearance and transmitted work | Open |
| ESC-IF-05 | Balance / roller | Safety element | Guard, safety action and unintended-release prevention | Open |
| ESC-IF-06 | Lever / fork | Banking | Travel limits, impact behavior and adjustment | Open |
| ESC-IF-07 | All moving elements | Plate / bridge / jewels | Pivot locations, endshake, side-shake and support stiffness | Open |
| ESC-IF-08 | Contact pairs | Lubrication process | Lubricant, location, quantity, aging and inspection | Open |
| ESC-IF-09 | Escapement | Shock-protection system | Shock input, retention, displacement and recovery | Open |
| ESC-IF-10 | Escapement | Timing instrument | Lift angle, event signal and measurement setup | Open |

## 6. Event ledger schema

Every future measured or simulated event record must contain, at minimum:

| Field | Description |
|---|---|
| architecture_id | Exact candidate architecture and revision |
| mechanism_revision | Controlled drawing / model revision |
| cycle_id | Complete balance-cycle identifier |
| half_cycle_id | Direction / half-cycle identifier |
| event_sequence | Monotonic event order within the cycle |
| component_id | Moving component that causes or receives the event |
| contact_pair_id | Named contacting surfaces, if any |
| event_type | Unlock, release, wheel advance, impulse, lock, drop, banking, safety |
| wheel_id | Applicable wheel, if a wheel is advanced |
| wheel_angle_before | Measured or simulated angle before event |
| wheel_angle_after | Measured or simulated angle after event |
| tooth_index_before_after | Tooth identity / index if the geometry supports it |
| balance_phase | Measured or modeled balance phase |
| time_stamp | Time and timebase source |
| evidence_class | Measured, sourced, modeled, assumed or test fixture |
| source_revision | Traceable evidence or model revision |

A record without a named event definition and component identity must not be used to close a speed ratio.

## 7. Relationship to WP-SQ-08 and WP-25

WP-SQ-08 defines the symbolic relationship:

`n_wheel = 60 × (f × b) / L`

WP-25 implements the general event-count calculation using explicitly supplied values. WP-SQ-10 supplies the event-definition questions needed before values for `b` and `L` can be approved.

For multi-wheel escapements, calculate each wheel's speed separately. Do not combine multiple coaxial wheels into one equivalent wheel unless the model explicitly retains their individual angular relationships and events.

The final going-train model must then include the actual arbor and mesh graph. No final ratio follows from frequency alone.

## 8. Verification and acceptance requirements

An event map is acceptable for architecture selection only when:
1. Both directions of the complete balance cycle are documented.
2. Each release, advancement, impulse, lock, drop and safety action is distinguished.
3. Every moving wheel and lever is individually identified.
4. The exact event-count convention is stated and independently reviewed.
5. Each wheel's advancement per event and events per revolution are defined from the candidate geometry.
6. The event sequence is consistent with the proposed final-stage train topology.
7. No unverified tooth count, wheel speed, gear ratio, angle, force, torque or energy is inserted.
8. The map identifies measurement points needed to validate the sequence on a fixture.
9. The architecture is reviewed for chronograph-on/off and reserve-state operation.
10. Square-package dimensions remain TBD until sourced component envelopes and C-01 geometry are available.

## 9. Unresolved questions and next evidence

| Question | Required evidence |
|---|---|
| Which Swiss lever variant is the reference? | Named technical reference, drawing and revision |
| Which Co-Axial implementation is the comparison reference? | Exact reference calibre / technical package and revision |
| What are the actual wheel tooth counts? | Applicable technical drawing or inspected physical sample |
| What is the exact wheel advancement per event? | Kinematic diagram, measured angular motion or validated model |
| What are lock, draw, drop and impulse values? | Dimensioned geometry and measurement protocol |
| What are the balance inertia and hairspring stiffness? | Supplier-confirmed or measured data |
| What are the required torque and energy margins? | WP-27/WP-28 measured test data |
| What shock protocol applies? | Approved standard or project requirement |
| Can the architecture fit the square core? | Dimensioned component envelopes and tolerance-aware CAD |
| What is the service burden? | Technical manual, tools, parts and qualified service review |

## 10. Disposition

**Current disposition:** functional event maps and interface questions are defined at a preliminary level. No event convention is approved for a final design, no wheel speed is numerically closed, and no geometry or escapement architecture is selected.

**Next action:** acquire or identify exact reference technical packages for one conventional Swiss lever movement and one Co-Axial implementation. Build source-traceable component-envelope and event-count registers from those references. If no sufficiently detailed public package exists, record the missing data and use a physical reference sample only after explicit purchase / inspection authorization.

No purchase, disassembly, destructive inspection, prototype fabrication, design freeze, merge or deployment is authorized by this work package.
