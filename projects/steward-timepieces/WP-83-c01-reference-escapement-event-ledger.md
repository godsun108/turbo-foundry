# STEWARD C-01 — WP-83 Reference Escapement Event Ledger

**Document ID:** C01-WP-83  
**Revision:** 0.1  
**Status:** Partial source-backed functional ledger; wheel-rate closure deliberately withheld  
**Predecessors:** WP-09, WP-25, WP-28, WP-80, WP-81, WP-82, WP-SQ-10, WP-SMEP-003  
**Reference cases:** Swiss lever (generic peer-reviewed mechanism study); Omega Calibre 2500A component architecture; generic Co-Axial event principle (Daniels), not an Omega-specific dynamic trace

## 1. Purpose and limits

WP-83 records only events that can be supported by the cited reference sources. It separates event order from wheel kinematics. This is not a complete mechanism simulation, a validated cycle trace, or a C-01 design selection.

The WP-SMEP-003 event-ledger schema remains authoritative. This document does not duplicate its validator. The current public sources are sufficient to identify several event types and component roles, but not sufficient to populate measured wheel-angle deltas, exact advancement counts per cycle for every independently rotating wheel, or all geometry-dependent event transitions.

**Important:** no numerical wheel speed is calculated in WP-83. Missing event counts and wheel rotations remain unresolved rather than inferred.

## 2. Reference case A — Swiss lever

### 2.1 Source-backed sequence

The peer-reviewed Swiss-lever study describes:
- an escape-wheel tooth held at the entry pallet's locking/rest face;
- balance impulse-pin engagement with the fork, initiating release;
- the escape-wheel tooth sliding over the pallet impulse face and transmitting energy through the fork to the balance;
- the end of impulse, followed by the wheel's fall to the opposite pallet's locking face;
- a detached balance arc after the fork reaches its banking limit;
- the alternating exit-side interaction on the opposite half-cycle.

The paper distinguishes release, impulse and fall as separate contact phases. It reports that release and impulse are particularly dissipative phases in the modeled contact, and that power-reserve state influences contact kinematics.

### 2.2 Partial event ledger

| Order | Component / contact | Event type | Source-backed functional description | Wheel advance count |
|---|---|---|---|---|
| A-01 | Entry pallet / escape-wheel tooth | lock | Tooth is held at the entry pallet rest face | Not quantified |
| A-02 | Balance impulse pin / fork horns | unlock | Balance pin moves the fork to withdraw the locking pallet | Not quantified |
| A-03 | Entry pallet / escape-wheel tooth | release | Tooth clears the locking/rest face | Not quantified |
| A-04 | Escape-wheel tooth / entry pallet impulse face | impulse | Wheel-to-pallet contact transmits energy through fork to balance | Not quantified |
| A-05 | Escape wheel / opposite pallet | drop | Tooth leaves impulse face and wheel proceeds toward the next locking face | Not quantified |
| A-06 | Exit pallet / escape-wheel tooth | lock | Opposite pallet arrests the wheel | Not quantified |
| A-07 | Balance / fork | detached_arc | Balance completes the remaining arc after the fork reaches bank | Not quantified |
| A-08 | Balance impulse pin / exit-side fork interface | return / unlock | Opposite half-cycle begins the exit-side interaction | Not quantified |

### 2.3 Kinematic disposition

The conventional two-advancement-events-per-complete-cycle / one-tooth-per-event relationship remains the conditional WP-SQ-08 comparison hypothesis. The source paper's qualitative sequence is consistent with alternating entry/exit pallet interaction, but the reviewed source text is not a C-01 tooth drawing or a controlled angular-motion trace. WP-83 therefore does not promote that hypothesis to an approved input.

Required next evidence: a specific reference calibre's technical drawing or a validated geometric model that identifies tooth count, exact tooth advancement, and the complete entry/exit cycle.

## 3. Reference case B — Omega Co-Axial Calibre 2500A

### 3.1 Source-backed component identities

Omega Technical Guide TG-19-C-001-FDE (Calibre 2500A, 6 July 2004) identifies:
- A — intermediate wheel;
- B — double coaxial wheel;
- C — escape pinion;
- D — escape wheel;
- E — pallet fork;
- F, G, H — three ruby pallet stones;
- J — ruby impulse stone;
- K — balance roller;
- L — ruby impulse pin.

The guide identifies the calibre as a 4 Hz / 28,800 A/h movement and describes the Co-Axial assembly. Its general functional description distinguishes two directional impulse paths; the generic four-stage illustrations are sourced separately to George Daniels and are not an Omega 2500A-specific dynamic trace:
- clockwise: balance roller K unlocks entry rest pallet F; an escape-wheel tooth delivers impulse to balance roller K through impulse stone J;
- counter-clockwise: balance roller K unlocks exit rest pallet H; a tooth of escape pinion C delivers impulse to balance roller K through lever impulse stone G.

The guide also gives model-specific lubrication instructions for both escape wheel and pinion. The Co-Axial reference is therefore not treated as lubrication-free.

Omega Working Instruction No. 54 (3 August 2017) further confirms that Co-Axial generations and calibre families require specific checking tools, microscope inspection and dynamic function checks. It explicitly notes a two-level to three-level design evolution.

### 3.2 Partial event ledger — entry-side path

| Order | Component / contact | Event type | Source-backed functional description | Wheel advancement count |
|---|---|---|---|---|
| B-E-01 | Balance roller K / entry rest pallet F | unlock | Roller K moves to release the entry-side locking contact | Not quantified |
| B-E-02 | Entry rest pallet F / escape-wheel D | release | Escape-wheel tooth is freed from entry-side rest | Not quantified |
| B-E-03 | Escape-wheel D / impulse stone J | impulse | Escape-wheel tooth delivers clockwise impulse to the balance roller | Not quantified |
| B-E-04 | Escape-wheel D / next locking contact | lock | Subsequent locking state is required by the mechanism; exact transition geometry not extracted here | Not quantified |

### 3.3 Partial event ledger — exit-side path

| Order | Component / contact | Event type | Source-backed functional description | Wheel advancement count |
|---|---|---|---|---|
| B-X-01 | Balance roller K / exit rest pallet H | unlock | Roller K moves to release the exit-side locking contact | Not quantified |
| B-X-02 | Exit rest pallet H / coaxial escapement assembly | release | Exit-side rest is released | Not quantified |
| B-X-03 | Escape pinion C / lever impulse stone G | impulse | Pinion tooth delivers counter-clockwise impulse through the lever impulse stone | Not quantified |
| B-X-04 | Coaxial escapement assembly / next locking contact | lock | Subsequent locking state is required by the mechanism; exact transition geometry not extracted here | Not quantified |

### 3.4 Kinematic disposition

The Omega guide establishes the component architecture and states that pinion C is solidary with escape wheel D within double Co-Axial wheel B. C and D therefore share one rigid-body angular velocity; their two contact paths remain separately identified. The guide does not establish a complete Omega 2500A-specific dynamic trace or unwrapped angular displacement. The four generic Co-Axial unlock/impulse illustrations are principle references, not a model-specific Omega event ledger.

The service instruction's check that all eight escape-wheel teeth reach the specified entry-side locking position is an inspection instruction; it is not by itself a complete per-cycle event count or a statement of pinion C's tooth count. Do not turn it into a numerical speed input.

Therefore:
- do not combine wheel D and pinion C into one equivalent wheel;
- do not assume they advance equally;
- do not infer that each impulse equals one tooth advancement;
- do not assume the Co-Axial family event convention from its name;
- leave both wheel speed calculations unresolved until the full angular/event mapping is verified.

## 4. Cross-reference event register

| Register item | Swiss lever | Omega 2500A Co-Axial |
|---|---|---|
| Balance target | C-01 target 4 Hz; reference paper is not a C-01 measurement | 4 Hz stated in technical guide |
| Distinct moving wheel elements | Escape wheel | Intermediate wheel A, coaxial wheel B, escape pinion C, escape wheel D |
| Directional impulse path | Alternating pallet/fork path | Escape-wheel-to-roller path one direction; pinion-to-lever impulse path opposite direction |
| Unlock/release distinct from impulse | Yes | Yes |
| Wheel advancement per event | Unresolved for C-01; conditional conventional hypothesis retained | Unresolved per independently rotating wheel |
| Events per complete cycle | Conditional conventional comparison only | Not closed per wheel |
| Events per wheel revolution | Requires exact tooth/geometry definition | Requires exact tooth/geometry definition |
| Exact wheel speed | Not calculated | Not calculated |
| C-01 package fit | Unknown | Unknown |
| Energy/timekeeping in C-01 | Unmeasured | Unmeasured |

## 5. Inputs explicitly withheld

The following values must remain null/TBD until source geometry or controlled measurement supports them:
- Swiss lever reference tooth count and tooth advance per event;
- Omega 2500A escape-wheel D tooth count as a design input;
- Omega 2500A escape-pinion C tooth count;
- each wheel's angular advance per event;
- events per complete balance cycle for each wheel;
- events per revolution for each wheel;
- wheel speed and exact final-stage ratio;
- wheel-to-pinion compound ratio and direction;
- C-01 barrel torque/speed envelope;
- C-01 component dimensions, material, lubricant and clearances.

## 6. Next verification actions

1. Extract the full Omega 2500A guide's escapement parts diagram and all function-check pages into a component-to-contact map; cite page/figure for every contact.
2. Obtain a traceable technical drawing or equivalent source for the Swiss-lever reference. The peer-reviewed contact papers remain the physics/measurement references, not the source of C-01 dimensions.
3. Build one event ledger per independently rotating wheel. Use WP-SMEP-003 validation; do not add wheel-advancement events until angular movement is explicitly documented.
4. Review both half-cycles and confirm cycle closure.
5. Once wheel counts and event conventions are approved, pass exact rational inputs to WP-81 and exact shaft/mesh topology to WP-25.
6. Only after the kinematic gate, begin geometry envelope and package integration. Do not release CAD from the current functional event tables.

## 7. Sources

- Rolland, J., Walter-Le Berre, H., Saulot, A., Berthier, Y. (2017), “Instrumentation of a contact with the Finite Element Method and experimental coupling: The case of the Swiss lever escapement mechanism,” *Tribology International* 111, 176–183, DOI 10.1016/j.triboint.2017.03.012. https://www.sciencedirect.com/science/article/pii/S0301679X17301299
- Omega, *Technical Guide TG-19-C-001-FDE, Calibre 2500A*, 6 July 2004, especially pages 1 and 7–11. Public technical-guide copy: https://boley.de/downloads/1ece3e416fd4423892bf2573756b92d1/OMEGA-2500.pdf
- Omega, *Working Instruction No. 54 — Checking the Co-Axial Escapement Functions*, 3 August 2017, especially pages 1–8. Public service-document copy: https://www.cousinsuk.com/PDF/categories/8649_WI_54_E.CHECKING%20THE%20CO-AXIAL%20ESCAPEMENT%20FUNCTIONSpdf.pdf

## 8. Disposition

WP-83 establishes partial, source-backed functional event sequences for two references. It does not close wheel advancement counts or wheel speeds and does not select the C-01 escapement.

**C-01 remains chronograph + weekday + date only. No month indication. No geometry release, procurement, fabrication, assembly, merge or deployment is authorized.**
\n\n## 9. WP-86 correction — rigid-body relationship\n\nOmega Technical Guide TG-19-C-001-FDE, page 7, explicitly describes escape pinion C as solidary with escape wheel D within double Co-Axial wheel B. C and D therefore share angular velocity and unwrapped angular displacement as parts of one rigid assembly. Their separate contact paths remain distinct in the functional event ledger. WP-86 supersedes any earlier wording that implied C and D rotate independently or must be assigned separate RPM values. No numerical speed is inferred.\n\n\n## 10. WP-86/WP-87 source and rigid-body corrections\n\nOmega Technical Guide TG-19-C-001-FDE, printed page 7, explicitly describes double Co-Axial wheel B as composed of pinion C solidary with escape wheel D. C and D must be modeled as one rigid rotating assembly with shared angular velocity, not as independent arbors. Their contact events remain distinct.\n\nThe four directional Co-Axial unlock/impulse illustrations are generic principle illustrations in George Daniels' *All in Good Time*, figures 5a–5d. They are not Omega Technical Guide figures 2.1–2.4. Omega guide pages 8–9 are lubrication instructions. Accordingly, the event rows in this document are generic Co-Axial functional references only and must not be represented as an Omega 2500A-specific measured or manufacturer-validated trace. WP-86 and WP-87 govern this source boundary.\n