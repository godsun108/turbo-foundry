# WP-SQ-08 — Escapement Event Convention and Final-Stage Speed Closure

- **Document ID:** SEB-C01-WP-SQ-08
- **Revision:** 0.1
- **Status:** Conditional analytical study; escapement architecture and event convention not approved
- **Branch:** `steward/c-01-movement-foundation`
- **Dependencies:** WP-09, WP-25, WP-28, WP-SQ-03, WP-SQ-05, WP-SQ-06 and WP-SQ-07
- **Controlled relationship register:** `data/c01-square-escapement-speed-constraints.csv`

## 1. Purpose

Close the mathematical relationship between the preliminary 4 Hz balance-frequency target and escape-wheel speed without selecting an escapement, inventing an escape-wheel tooth count, or assigning final-stage gear teeth.

WP-25 already provides the exact-rational helper `compare_escapement_frequency`. This study uses its explicit event-count convention and preserves WP-25 as the calculation authority. It does not add a competing kinematic solver.

## 2. Controlled frequency definitions

WP-09 defines the preliminary C-01 balance frequency as 4 Hz and derives 28,800 vibrations per hour:

- A **complete balance oscillation / cycle** is one full return to the same phase and direction.
- A **beat** is one half-oscillation.
- At exactly 4 complete cycles per second, there are 8 beats per second.
- Full-cycle period: 1/4 s = 0.250 s.
- Beat interval: 1/8 s = 0.125 s.
- Beat count per hour: 4 cycles/s × 2 beats/cycle × 3,600 s/h = 28,800 beats/h.

These are kinematic conversions of the target frequency, not a measured oscillator result or a timekeeping-performance claim.

## 3. General event relationship

Define:

- (f) = balance complete cycles per second (Hz);
- (b) = escapement advancement events per complete balance cycle;
- (L) = corresponding escape-wheel advancement events per escape-wheel revolution;
- (N) = escape-wheel tooth count, when one tooth advancement corresponds to each event.

Then:

[
n_{escape} = 60rac{f b}{L}quadmathrm{rpm}
]

This is the same conditional relationship implemented by WP-25. The event definitions must describe the actual escapement kinematics. The formula does not assume that tooth count alone determines event count.

If one tooth advances per event, then (L=N), giving:

[
n_{escape} = 60rac{f b}{N}
]

At the preliminary 4 Hz target:

[
n_{escape} = rac{240b}{N}quadmathrm{rpm}
]

## 4. Conventional lever-escapement comparison case

For a conventional Swiss lever escapement comparison case only, use the explicitly stated conditional convention:

1. Two escapement advancement events occur per complete balance cycle (one per beat).
2. One escape-wheel tooth advances per event.
3. Therefore, (b=2) and (L=N).

At 4 Hz:

[
n_{escape} = 60rac{4	imes2}{N}
=rac{480}{N}quadmathrm{rpm}
]

This is a useful reference relationship, not an approved C-01 escapement selection. The actual escape-wheel tooth count (N) remains TBD. No tooth count is proposed by this document.

The phrase “one event per beat” is used here for the wheel-advancement event. The escapement's detailed lock, unlock, impulse, drop and safety sequence must be established from the selected geometry and validated kinematics; those actions must not be casually counted as interchangeable events.

## 5. Alternative event convention sensitivity

If an architecture instead produces one relevant wheel-advancement event per complete balance cycle, then (b=1). With one tooth advance per event:

[
n_{escape}=rac{240}{N}quadmathrm{rpm}
]

This is an event-count sensitivity case, not a claim that a particular alternative escapement has been selected or that this event convention is mechanically realizable for C-01.

The difference between (b=1) and (b=2) changes the required escape-wheel speed by a factor of two. Consequently, the event convention must be approved before final-stage ratio synthesis.

## 6. Conditional fourth-wheel to escape-wheel interface

WP-SQ-03/WP-SQ-06 retain the fourth arbor as a **candidate** direct running-seconds source at 1 rpm. If that role is approved and the fourth wheel directly drives an escape-wheel pinion through one external mesh:

[
left|rac{n_{escape}}{n_{fourth}}ight|
=rac{Z_{fourth wheel}}{Z_{escape pinion}}
]

With (n_{fourth}=1) rpm and the conventional lever comparison case:

[
rac{Z_{fourth wheel}}{Z_{escape pinion}}
=rac{480}{N}
]

For the general event model:

[
rac{Z_{fourth wheel}}{Z_{escape pinion}}
=60rac{f b}{L,n_{fourth}}
]

These equations establish a constraint only. No wheel or pinion tooth counts, module, center distance, profile shift, gear geometry, or physical layout is assigned. If the final stage includes an idler, compound arbor, non-standard transmission or a different fourth-wheel role, the path and direction must be modeled explicitly in WP-25.

## 7. Reconciliation with existing engineering packages

- **WP-09:** controls the 4 Hz preliminary frequency target and balance/escapement verification needs.
- **WP-25:** remains the exact-rational authority for the event relationship and complete shaft-path speed/direction calculations.
- **WP-28:** requires measured torque, speed, event definition and power matching at a declared physical interface; this study supplies none of those measurements.
- **WP-SQ-06:** retains the conditional center-to-fourth 60:1 speed relationship.
- **WP-SQ-07:** retains algebraic allocation only; no tooth schedule is promoted.
- **WP-18/WP-26/WP-38/WP-39:** may be used for bounded gear candidate synthesis and tooth geometry screening only after explicit design bounds and geometry are approved.

## 8. Required decisions and evidence

| Input / decision | Current disposition | Evidence needed |
|---|---|---|
| Balance frequency | 4 Hz preliminary target | Approved requirement and measured timing trials |
| Escapement architecture | Open | Trade study and approved decision |
| Events per complete balance cycle (b) | Open; comparison case uses 2 | Selected escapement kinematic definition |
| Events per escape-wheel revolution (L) | Open | Tooth/event geometry and validated kinematics |
| Escape-wheel tooth count (N) | TBD | Controlled design definition |
| Fourth arbor direct seconds role | Conditional hypothesis | Approved functional architecture |
| Fourth-to-escape topology | Open | Controlled arbor/gear/mesh graph |
| Gear module/profile/shift | TBD | Approved gear design basis |
| Torque and power envelope | TBD | WP-27/WP-28 measured source and load data |
| Physical center distance and tolerances | TBD | Approved coordinates and tolerance analysis |

## 9. Acceptance criteria

1. Full-cycle frequency, beat frequency and units are distinguished correctly.
2. The general event equation matches the WP-25 implementation.
3. The conventional lever comparison case explicitly states (b=2), one advancement per beat and (L=N).
4. Alternative event conventions remain sensitivity cases, not selected architectures.
5. The escape-wheel tooth count remains an explicit unknown.
6. The fourth-to-escape ratio remains conditional on the fourth-arbor role and direct external-mesh topology.
7. No tooth counts, gear dimensions, torque, efficiency, amplitude, reserve or performance are invented.
8. No escapement, gear train, or movement architecture is approved or frozen.
9. C-01 remains chronograph + weekday + date; month and moon phase remain assigned to LUNAR.

## 10. Conclusion and disposition

The 4 Hz target implies 8 beats per second. Under the conventional lever comparison convention of one escape-wheel tooth advancing per beat, escape-wheel speed is (480/N) rpm. This establishes the missing symbolic relationship needed for the final going-train stage, but it does not provide a numeric RPM until the escape-wheel tooth count and escapement event convention are approved.

**Disposition: analytical relationship documented; escapement selection, event convention, tooth count, final-stage topology and gear schedule remain open.**
