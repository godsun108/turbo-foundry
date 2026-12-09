# STEWARD C-01 — WP-84 Escapement Evidence Extraction and Kinematic Gap Register

**Document ID:** C01-WP-84  
**Revision:** 0.1  
**Status:** Source extraction completed for Omega 2500A; Swiss-lever reference geometry and all wheel-rate closures remain open  
**Branch:** `steward/c01-wp79-calendar-drive-correction-contract-v1`  
**Predecessors:** WP-80, WP-81, WP-82, WP-83, WP-SQ-08, WP-SQ-10, WP-SMEP-003, WP-25  
**Scope:** Traceable public-source extraction and evidence classification only. No escapement selection, copied geometry, numeric speed closure, CAD release or physical work.

## 1. Purpose

WP-84 advances WP-83 by extracting the available component identities and explicit tooth evidence from the Omega Calibre 2500A technical guide, then separating those facts from unresolved kinematic inputs.

It also defines the evidence required to close a specific conventional Swiss-lever reference. The peer-reviewed Swiss-lever studies remain useful for contact physics and measurement methods, but they do not supply a controlled, dimensioned reference calibre for this project.

The WP-SMEP-003 event-ledger schema remains authoritative. WP-81 remains the exact-rational wheel-advancement calculator; WP-25 remains the going-train ratio and path authority.

## 2. Controlled C-01 boundary

- C-01 remains a square automatic chronograph with weekday and date.
- Month indication and month mechanism are excluded.
- The 4 Hz / 28,800 vph oscillator value is a project target/reference frequency, not measured C-01 performance.
- No physical escapement architecture or reference-calibre geometry is selected.
- No CAD, procurement, fabrication, assembly, merge or deployment is authorized by this package.

## 3. Omega 2500A source extraction

### 3.1 Primary source

Omega, *Technical Guide TG-19-C-001-FDE, Calibre 2500A*, dated 6 July 2004. The publicly accessible copy reviewed for this package identifies the movement as 4 Hz / 28,800 A/h and includes the escapement assembly, lubrication instructions and spare-parts list.

Source URL: https://myretrowatches.co.uk/wp-content/uploads/2024/01/Omega-calibre-2500A.pdf

Relevant pages:
- Page 1: calibre identity and frequency.
- Page 7: assembly sequence; co-axial wheel and pallet fork are positioned under the pallet bridge.
- Pages 8–9: separate escape-wheel and pinion lubrication procedures.
- Pages 13–14: spare-parts identities.

### 3.2 Component identity register

| Guide identity | Component | Evidence | Kinematic status |
|---|---|---|---|
| A | Intermediate wheel | Functional description in WP-82/WP-83 source extraction | Exact tooth count and event role not closed |
| B | Double coaxial wheel assembly | Omega states pinion C is solidary with escape wheel D | One rigid-body rotation; separate contact paths |
| C | Escape pinion within B | Functional description; solidary with D | Shared angular velocity with D; own tooth/leaf count unresolved |
| D | Escape wheel within B | Functional description; solidary with C | Shared angular velocity with C; eight-tooth evidence recorded below |
| E | Pallet fork | Functional description and parts list identify pallet fork, spare part 2500 40.010 | Geometry and contact sequence not dimensionally extracted |
| F, G, H | Ruby pallet stones | Functional description identifies three distinct stones | Individual surface geometry and motion not extracted |
| J | Ruby impulse stone | Functional description identifies escape-wheel-side impulse recipient | Contact geometry not extracted |
| K | Balance roller | Functional description identifies roller | Geometry and angular phase not extracted |
| L | Ruby impulse pin | Functional description identifies impulse pin | Geometry and angular phase not extracted |

The spare-parts list separately identifies:
- 2500 30.039 — intermediate escape wheel;
- 2500 30.040 — co-axial wheel;
- 2500 40.010 — pallet fork;
- 2500 40.050.21 — complete balance.

Important distinction: part 2500 30.039 is named the *intermediate escape wheel*. It must not be silently relabelled as escape pinion C or escape wheel D. The functional description identifies C and D as elements of the double coaxial wheel B. The available text does not provide a complete arbor/gear coupling drawing sufficient to close every shaft relationship.

### 3.3 Explicit tooth evidence

**Escape wheel D — eight teeth: source-supported.**

On page 8, the manufacturer’s escape-wheel lubrication procedure instructs the watchmaker to apply a small quantity of lubricant to one tooth tip, advance the escapement by one tooth, and repeat the operation eight times until all teeth have been lubricated. This is explicit manufacturer procedure evidence for an eight-tooth escape wheel in this 2500A reference.

This is a component tooth-count fact. It does **not** establish:
- how many teeth wheel D advances during each half-cycle;
- how many advancement events occur per complete balance cycle;
- whether each impulse corresponds to one tooth;
- events per revolution under the WP-SMEP-003 definition;
- wheel D RPM.

**Pinion C — tooth/leaf count unresolved.**

Page 9 gives a separate pinion lubrication procedure: apply lubricant to two pinion tooth tips and move the escapement three or four teeth after the first application. This procedure does not state the total pinion tooth/leaf count and does not provide a complete angular event map. Do not infer the total count from the two lubricated tips or the movement instruction.

**Intermediate escape wheel 2500 30.039 — eight leaves reported in a separate 2500-series comparison document, mapping not accepted here.**

A separate Omega 2500A/B/C/D comparison sheet identifies part 2500 30.039 as an intermediate escape wheel with an eight-leaf pinion for the 2500A. However, without a controlled cross-reference drawing proving its relationship to the functional labels A/B/C/D, this value is recorded as a part-level observation only. It must not be assigned to pinion C.

Comparison-sheet URL: https://www.cousinsuk.com/PDF/categories/4435_Omega%202500A%2C2500B%2C2500C%2C2500D.pdf

### 3.4 Functional path separation

WP-83's source-backed functional description remains:
- one balance direction: entry-side release followed by impulse through escape wheel D to impulse stone J / balance roller K;
- opposite balance direction: exit-side release followed by impulse from pinion C through lever impulse stone G.

The two impulse paths must remain distinct in the event register, but C and D are solidary parts of B and share the same angular velocity and angular displacement (with a fixed, as-yet-unmeasured phase offset). Their tooth pitches, contact functions and contact-event identities differ; they are not independently rotating wheels.

### 3.5 Service and measurement implications

The guide requires microscope inspection of escapement lubrication and specifies distinct lubricant placement on the escape wheel and pinion. It also states that the Co-Axial acoustic signals are less clear than those of traditional escapements and that measuring equipment must be adjusted accordingly.

Therefore the Co-Axial challenger needs an explicit measurement plan for event detection and angular motion; a conventional timegrapher signal convention cannot simply be presumed equivalent.

## 4. Omega 2500A per-element evidence ledger

| Moving element | Identity / role | Tooth evidence | Advancement per event | Events per complete cycle | Events per revolution | RPM |
|---|---|---|---|---|---|---|
| Intermediate escape wheel 2500 30.039 | Named spare part upstream of co-axial wheel | 8-leaf pinion reported in comparison sheet; functional mapping unresolved | TBD | TBD | TBD | Not calculated |
| Escape wheel D | Coaxial escapement element; entry-side impulse path | 8 teeth, manufacturer lubrication procedure | TBD | TBD | TBD | Not calculated |
| Escape pinion C | Coaxial escapement element; exit-side impulse path | TBD | TBD | TBD | TBD | Not calculated |

No values are populated by assumption. The ledger is per independently rotating element, not per assembly name.

## 5. Swiss-lever reference evidence gap

The peer-reviewed sources cited in WP-82 establish the conventional Swiss-lever functional phases and document high-speed contact observation, release/impulse/fall behavior, friction and reserve-state effects. They do not, in the material reviewed, provide a controlled C-01-ready reference calibre drawing and a complete tooth/event schedule.

Before a Swiss-lever reference can supply WP-81 inputs, obtain one of:
1. A manufacturer technical guide or parts drawing for a named reference calibre that identifies the escape wheel, pallet fork, balance roller and relevant tooth count; or
2. A traceable, validated geometric model with provenance and a reproducible full-cycle motion trace.

Required extraction fields:
- named calibre and exact revision;
- source page/figure and document provenance;
- escape-wheel tooth count and tooth identity convention;
- entry and exit locking faces;
- wheel angular position at each lock;
- unwrapped angular advance between consecutive locks;
- advancement events per half-cycle and per complete balance cycle;
- event count per full wheel revolution;
- release, impulse, drop/fall, lock, banking and detached arc as separate records;
- safety geometry and relevant clearances;
- measurement method and uncertainty.

Until these fields are supported, the conventional two-advancement-events-per-cycle / one-tooth-per-event relation remains a conditional comparison hypothesis only.

## 6. WP-SMEP-003 event-ledger implementation contract

For each independently rotating wheel:
1. Create separate component and arbor identities.
2. Record each half-cycle separately.
3. Record unlock, release, impulse, drop/fall, lock and detached balance arc as distinct events where applicable.
4. Add a `wheel_advancement` record only when the wheel's unwrapped angular position before and after the event is supported by source geometry or measurement.
5. Set `advances_wheel=true` only on that explicit advancement record.
6. Keep event count per cycle and event count per revolution as independently evidenced quantities.
7. Validate using the existing WP-SMEP-003 tool and tests; do not create a duplicate schema or validator.

A tooth count alone is insufficient to calculate wheel speed. An event count alone is also insufficient unless the per-revolution count and the exact event convention for that wheel are established.

## 7. WP-81 / WP-25 calculation handoff

Only after the evidence ledger is reviewed and complete may values be passed to WP-81.

For each wheel, the required inputs remain explicit:
- balance cycles per second;
- advancement events per complete balance cycle for that wheel;
- advancement events per full revolution of that wheel.

WP-81 performs exact-rational arithmetic from supplied values; it does not decide those values.

WP-25 may then represent the actual arbor/gear topology and compound relationships. It must not collapse the Omega coaxial wheel and pinion paths into one synthetic gear without a documented rigid coupling and validated topology.

## 8. Acceptance criteria

- Omega 2500A component labels A–L remain traceable to the technical guide.
- Spare part 2500 30.039 is not conflated with escapement pinion C.
- The eight-tooth escape-wheel evidence is attributed to the manufacturer’s page-8 lubrication procedure.
- Pinion C total tooth/leaf count remains unresolved.
- Every independently rotating wheel has its own event ledger.
- No RPM is calculated without explicit events per cycle and events per revolution for that wheel.
- Swiss-lever comparison remains conditional until a named reference drawing or validated motion model is obtained.
- WP-SMEP-003 remains the sole event-ledger schema authority.
- No architecture, geometry, or package is selected by this evidence package.

## 9. Next work

1. Obtain and inspect the Omega 2500A escapement parts/assembly drawings at page-image resolution to resolve the physical relationship between parts 30.039 and 30.040 and the functional labels A–D.
2. Obtain a traceable Swiss-lever reference-calibre technical drawing and construct its source-backed full-cycle event ledger.
3. Close both half-cycles for each candidate independently rotating wheel.
4. Run the existing WP-SMEP-003 validator on evidence-backed records.
5. Only then populate WP-81 inputs and evaluate the actual WP-25 arbor path.
6. After kinematic closure, develop the C-01 interface and packaging envelope as a separate evidence-gated work package.

## 10. Sources

- Omega, *Technical Guide TG-19-C-001-FDE, Calibre 2500A*, 6 July 2004, pages 1, 7–9, 13–14. https://myretrowatches.co.uk/wp-content/uploads/2024/01/Omega-calibre-2500A.pdf
- Omega, *Working Instruction No. 54 — Checking the Co-Axial Escapement Functions*, 3 August 2017. https://www.cousinsuk.com/PDF/categories/8649_WI_54_E.CHECKING%20THE%20CO-AXIAL%20ESCAPEMENT%20FUNCTIONSpdf.pdf
- Omega 2500A/B/C/D comparison sheet, including part 2500 30.039 description. https://www.cousinsuk.com/PDF/categories/4435_Omega%202500A%2C2500B%2C2500C%2C2500D.pdf
- Rolland, J., Walter-Le Berre, H., Saulot, A., Berthier, Y. (2017), “Instrumentation of a contact with the Finite Element Method and experimental coupling: The case of the Swiss lever escapement mechanism,” *Tribology International* 111, 176–183, DOI 10.1016/j.triboint.2017.03.012.

## 11. Disposition

WP-84 improves the Omega 2500A evidence register and establishes an explicit eight-tooth fact for escape wheel D. It does not close the pinion C tooth count, the per-wheel event convention, the Swiss-lever reference geometry, or any wheel speed. No escapement is selected.

**C-01 remains chronograph + weekday + date only. No month indication. No CAD release, procurement, fabrication, assembly, merge or deployment is authorized.**
\n\n## 11. WP-86 correction — rigid-body relationship\n\nOmega Technical Guide TG-19-C-001-FDE, page 7, explicitly states that escape pinion C is solidary with escape wheel D within double Co-Axial wheel B. They therefore share angular velocity and unwrapped angular displacement. Their distinct impulse/contact paths must still be tracked separately. WP-86 supersedes any earlier language that implied independent rotation or separate RPM calculations for C and D. No numerical speed is inferred.\n\n\n## 12. WP-86/WP-87 source and rigid-body corrections\n\nOmega Technical Guide TG-19-C-001-FDE, printed page 7, explicitly states that double Co-Axial wheel B comprises pinion C solidary with escape wheel D. C and D are therefore one rigid rotating assembly and must not be assigned separate arbors or separate RPM values. Retain separate C-side and D-side contact identities.\n\nThe generic clockwise/counter-clockwise Co-Axial event figures belong to George Daniels' *All in Good Time*, figures 5a–5d, not Omega guide pages 8–9. Those Omega pages contain lubrication instructions. The generic sequence is not an Omega 2500A-specific dynamic trace. WP-86 and WP-87 supersede any earlier attribution to Omega-specific figures or any model of C and D as independently rotating wheels.\n