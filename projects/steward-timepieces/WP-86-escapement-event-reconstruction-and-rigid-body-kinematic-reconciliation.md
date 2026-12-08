# STEWARD C-01 — WP-86 Escapement Event Reconstruction and Rigid-Body Kinematic Reconciliation

**Document ID:** C01-WP-86  
**Revision:** 0.1  
**Status:** Partial source-backed Omega event ledger; ETA reference event sequence and all numerical speed closures remain open  
**Branch:** `steward/c01-wp79-calendar-drive-correction-contract-v1`  
**Predecessors:** WP-80 through WP-85, WP-SQ-08, WP-SQ-10, WP-SMEP-003, WP-25  
**Scope:** Reconstruct only events explicitly shown in manufacturer documentation, correct the Omega rigid-body model, and define the remaining measurement/evidence gates.

## 1. Purpose and controlling correction

WP-86 advances from component identity to source-backed event reconstruction.

**Critical manufacturer statement:** Omega's Calibre 2500A Technical Guide TG-19-C-001-FDE, page 7, describes the double Co-Axial wheel B as comprising escape pinion C, which is solidary with escape wheel D. The two functional tooth systems therefore belong to one rigidly coupled rotating assembly.

This corrects the overly cautious/incorrect separate-wheel treatment in the earlier WP-83 and WP-84 language. C and D must not be modeled as independently rotating arbors. They have the same angular velocity and angular displacement as a rigid assembly, while retaining separate contact roles and potentially different tooth/leaf counts.

**Kinematic consequence:** one assembly-level rotational speed applies to C and D. A separate event ledger may still record the C-side and D-side interactions. Event count per cycle and angular displacement must be reconstructed from the actual alternating contact sequence; they cannot be inferred by adding or equating impulse contacts.

## 2. Controlled C-01 boundary

- C-01 remains a square automatic chronograph with weekday and date only.
- Month indication and month mechanism are excluded.
- 4 Hz remains a project target/reference frequency, not measured C-01 performance.
- No escapement architecture is selected.
- No reference geometry is transferred into C-01.
- No CAD release, procurement, fabrication, assembly, merge or deployment is authorized.

## 3. Omega 2500A — rigid assembly and component roles

### 3.1 Manufacturer source

Omega, *Technical Guide TG-19-C-001-FDE, Calibre 2500A*, dated 6 July 2004:
https://boley.de/downloads/1ece3e416fd4423892bf2573756b92d1/OMEGA-2500.pdf

Page 7, section 1.1, explicitly identifies:
- A — intermediary wheel;
- B — double Co-Axial wheel;
- C — escape pinion, solidary with D;
- D — escape wheel;
- E — pallet fork;
- F and H — rest/locking pallet stones;
- G — lever impulse stone;
- J — balance-roller impulse stone;
- K — balance roller;
- L — impulse pin.

Page 8, figures 2.1 and 2.2, documents the clockwise balance-side unlock and impulse path. Page 9, figures 2.3 and 2.4, documents the counter-clockwise path. Page 11 documents the escape-wheel lubrication procedure and pinion lubrication procedure.

### 3.2 Rigid-body register

| Assembly ID | Element | Relationship | Rotational treatment |
|---|---|---|---|
| O2500-COAX-B | Escape pinion C | Solidary with D per Omega guide | Same angular position, velocity and displacement as D |
| O2500-COAX-B | Escape wheel D | Solidary with C per Omega guide | Same angular position, velocity and displacement as C |
| O2500-COAX-B | Combined B assembly | Coaxial compound rotating assembly | One assembly-level arbor/rotation model pending exploded-view confirmation of bearing/arbor construction |
| O2500-INTERMEDIATE-A | Intermediary wheel A | Drives B in the functional description | Separate upstream rotating element; exact gear tooth relationship not closed |
| O2500-PALLET-E | Pallet fork E | Oscillates between functional states | Not a continuously rotating wheel |
| O2500-BALANCE-K | Balance roller K | Fixed to sprung balance | Oscillatory angular motion, not a train wheel |

**Important:** C and D share angular velocity because Omega explicitly describes them as solidary. This does not imply equal tooth counts, equal contact counts, or identical contact geometry.

## 4. Omega 2500A — source-backed partial event ledger

The sequence below is a **generic Co-Axial functional reference**, not an Omega 2500A-specific motion trace. The four directional illustrations commonly reproduced as figures 5a–5d in George Daniels' *All in Good Time* describe the general Co-Axial action. They are not figures 2.1–2.4 in the Omega 2500A technical guide. The Omega 2500A guide establishes the component architecture and C/D rigid coupling, but the cited pages 8–9 are lubrication instructions, not the four dynamic event diagrams. This source boundary is mandatory: do not present the generic event sequence as an Omega-calibre-specific measured or manufacturer-validated sequence.

| Order | Figure | Balance direction | Component/contact | Event | Source-backed description | Wheel advancement |
|---|---|---|---|---|---|---|
| G-COAX-01 | Daniels 5a | Clockwise | Roller K / entry rest stone F / escape-wheel tooth a | unlock | Clockwise rotation of roller K unlocks tooth a from entry rest stone F | Not quantified |
| G-COAX-02 | Daniels 5b | Clockwise | Escape-wheel tooth b / roller impulse stone J | impulse | Tooth b delivers clockwise impulse to roller K through impulse stone J | Not quantified |
| G-COAX-03 | Daniels 5c | Counter-clockwise | Roller K / exit rest stone H / tooth c | unlock | Counter-clockwise balance rotation unlocks tooth c from exit rest stone H | Not quantified |
| G-COAX-04 | Daniels 5d | Counter-clockwise | Escape-pinion tooth d / lever impulse stone G | impulse | Tooth d of pinion C delivers counter-clockwise impulse through lever impulse stone G | Not quantified |

### 4.1 What the generic Co-Axial figures establish

- Two different balance directions use two different impulse paths.
- Entry-side unlocking is associated with rest stone F.
- Exit-side unlocking is associated with rest stone H.
- The clockwise impulse path uses escape wheel D and balance-roller impulse stone J.
- The counter-clockwise impulse path uses pinion C and lever impulse stone G.
- C and D are rigidly coupled, so both contact paths act on the same rotating Co-Axial assembly.

### 4.2 What the generic figures do not establish

The four figures do not, by themselves, establish:
- exact angular position of assembly B at each event;
- angular displacement of B between consecutive locking states;
- whether a particular event corresponds to a full tooth pitch, partial tooth pitch, or another angular increment;
- the exact number of wheel-advancement events in one complete balance cycle under WP-SMEP-003 semantics;
- events per full revolution of B;
- pinion C's total leaf count;
- a numerical RPM for B.

No wheel-advancement record is populated in WP-86 because no before/after unwrapped angular values are supplied by these figures.

## 5. Omega tooth-count evidence reconciliation

### 5.1 Escape wheel D

On page 11, the manufacturer lubrication procedure instructs the watchmaker to apply lubricant to one escape-wheel tooth tip, advance the escapement by one tooth, and repeat the operation eight times until all teeth have been lubricated.

This supports an eight-tooth count for the escape wheel in the 2500A reference. It does not establish the number of teeth advanced per balance half-cycle or the full-cycle event convention.

### 5.2 Pinion C

The same page gives a separate pinion lubrication instruction involving two tooth tips and a 3–4 tooth movement between applications. It does not state the total pinion leaf count. No total count is inferred.

### 5.3 Intermediate escape wheel 30.039

The later Omega technical guide's version-comparison table identifies the *intermediate escape wheel* part 722250030039 and states that its pinion has 8 leaves for versions 2500A and 2500B. This is not pinion C. The same table separately identifies the Co-Axial wheel part 722250030040 and gives its pinion diameter as 1.999 mm.

Source: Omega, *Technical Guide TG-19-C-001-E-H, Calibre 2500*, revision H, 29 September 2011, printed page 4:
https://www.cousinsuk.com/PDF/categories/4435_Omega%202500A%2C2500B%2C2500C%2C2500D.pdf

The guide's component identities must remain distinct:
- intermediate escape wheel 30.039 and its 8-leaf pinion;
- Co-Axial wheel 30.040;
- functional Co-Axial elements C and D, solidary within assembly B.

No one-to-one part-number-to-functional-label crosswalk is asserted beyond what the manufacturer drawings and callouts explicitly show.

## 6. ETA 2824-2 — reference event reconstruction status

### 6.1 Manufacturer source

ETA, *Technical Communication CT 2824-2 FDE 481688 20*, 12 June 2015:
https://myretrowatches.co.uk/wp-content/uploads/2023/03/ETA-2824-2.pdf

The technical communication identifies:
- position 9 — escape wheel, article 7613226056473;
- position 10 — intermediate wheel, assembled;
- position 11 — third wheel;
- position 12 — second wheel;
- position 21 — pallet fork, article 7613226047174;
- position 22 — jewelled pallet bridge;
- position 23 — timed balance, regulated;
- position 24 — balance bridge assembly.

The document identifies 28,800 A/h frequency. It does not provide a full dynamic entry/exit event trace or an explicit escape-wheel tooth count in the extracted component list.

### 6.2 Tooth-count qualification

A secondary movement reference reports 20 teeth for the ETA 2824-2 escape wheel. This remains secondary-source evidence and is not promoted to manufacturer-confirmed input.

Secondary reference:
https://opentimegrapher.org/calibres/eta/2824-2/

Before the 20-tooth value is used in an engineering calculation, verify it with a traceable high-resolution part drawing, a confirmed part image with all teeth countable, or a measured reference component and documented inspection.

### 6.3 Event reconstruction status

WP-86 does not invent ETA 2824-2 entry/exit events from its parts list. A component list and exploded assembly order establish identity and assembly context, not the exact dynamic sequence or angular advance.

The Swiss-lever functional sequence in WP-83 remains a generic literature-backed mechanism description, not a validated ETA 2824-2 motion trace. To elevate it to an ETA-specific ledger, obtain a source that identifies the 2824-2 escape-wheel and pallet geometry or a controlled motion/inspection record for the named calibre.

## 7. Corrected kinematic model

### 7.1 Omega Co-Axial assembly

For the 2500A reference, model B as one rigid assembly with:
- one assembly angle θ_B(t);
- one angular velocity ω_B(t);
- one angular acceleration α_B(t).

The functional tooth contacts remain separately identified:
- D-side escape-wheel tooth contact with J;
- C-side pinion tooth contact with G.

The shared assembly relationship is:

[
	heta_C(t)=	heta_D(t)=	heta_B(t)+	ext{fixed phase offsets}
]

[
omega_C(t)=omega_D(t)=omega_B(t)
]

The fixed phase offset is a geometric relationship to be extracted from the actual component drawing; no numerical phase angle is assigned here.

### 7.2 Event-rate closure

A valid assembly speed calculation still requires:
- complete balance-cycle definition;
- number of B-assembly advancement events per complete cycle;
- net unwrapped angular advance of B over that cycle;
- events per complete revolution under the same explicit event convention.

A tooth count for D alone is not sufficient. The two functional impulse paths do not automatically imply two equal tooth advances per complete cycle.

### 7.3 ETA Swiss-lever reference

Keep the ETA escape wheel as its own independently rotating wheel. Do not populate its events-per-cycle or events-per-revolution values until a traceable full-cycle event/angle record exists.

## 8. WP-SMEP-003 validation disposition

The existing validator remains the sole event-ledger schema authority.

WP-86's four Omega records are classified as source-backed unlock/impulse events only. They contain no `wheel_advancement` records and therefore contribute zero inferred advancement events to the validator. This is intentional: the validator must not turn a contact event into wheel advancement.

The source-backed records are suitable as a partial event register, not as a complete cycle or rate input. A future measured ledger must add explicit `wheel_advancement` records with unwrapped before/after angles and provenance.

No duplicate validator, event schema, or speed solver is introduced.

## 9. Acceptance criteria

- Omega C and D are recorded as rigidly coupled within B.
- The same angular velocity is assigned to C and D.
- C-side and D-side contact paths remain separately identified.
- The eight-tooth fact is attributed to escape wheel D, not to pinion C.
- The eight-leaf fact is attributed to intermediate escape wheel part 30.039, not to C.
- The 1.999 mm pinion diameter for part 30.040 is not converted into a tooth count.
- Generic Co-Axial figures 5a–5d are represented as four partial principle-reference events, not as an Omega 2500A-specific motion trace.
- No unsupported lock, drop, wheel advancement or full-cycle event is inserted.
- ETA 2824-2 remains a named Swiss-lever reference with component identities, but no fabricated dynamic trace.
- No wheel speed is calculated.
- WP-SMEP-003, WP-81 and WP-25 remain the authorities.
- No escapement selection or geometry release is made.

## 10. Next work

1. Inspect the Omega 2500A figure and exploded views at high resolution to establish the fixed C/D phase relationship and confirm the assembly/arbor construction.
2. Obtain a traceable ETA 2824-2 escape-wheel detail or inspect a confirmed part to establish the 20-tooth claim.
3. Obtain a source-backed Swiss-lever entry/exit motion trace for ETA 2824-2, or keep the generic Swiss-lever literature model explicitly separate.
4. Build a complete Omega B-assembly cycle ledger only when lock states and unwrapped angular positions can be evidenced.
5. Build the ETA 2824-2 ledger only when reference-specific events and angles can be evidenced.
6. Validate source-backed and measured records with WP-SMEP-003.
7. Pass only approved wheel-specific event counts and arbor topology to WP-81 and WP-25.
8. Keep C-01 packaging downstream of kinematic closure.

## 11. Sources

- Omega, *Technical Guide TG-19-C-001-FDE, Calibre 2500A*, 6 July 2004, especially section 1.1, printed page 7, for the component description and C/D solidary relationship; printed pages 8–9 are lubrication procedures, not the four event diagrams. https://myretrowatches.co.uk/wp-content/uploads/2024/01/Omega-calibre-2500A.pdf\n- George Daniels, *All in Good Time: Reflections of a Watchmaker* (2013), Co-Axial escapement event diagrams 5a–5d, principle-reference only; not Omega 2500A-specific validation.
- Omega, *Technical Guide TG-19-C-001-E-H, Calibre 2500*, revision H, 29 September 2011, printed page 4. https://www.cousinsuk.com/PDF/categories/4435_Omega%202500A%2C2500B%2C2500C%2C2500D.pdf
- ETA, *Technical Communication CT 2824-2 FDE 481688 20*, 12 June 2015. https://myretrowatches.co.uk/wp-content/uploads/2023/03/ETA-2824-2.pdf
- Open Timegrapher, ETA 2824-2 reference page, secondary source for 20-tooth claim. https://opentimegrapher.org/calibres/eta/2824-2/
- Rolland et al. (2017), “Instrumentation of a contact with the Finite Element Method and experimental coupling: The case of the Swiss lever escapement mechanism,” *Tribology International* 111, 176–183, DOI 10.1016/j.triboint.2017.03.012.

## 12. Disposition

WP-86 corrects the Omega 2500A rigid-body model: C and D are solidary parts of one double Co-Axial wheel assembly B and share one angular velocity. It records the four directional unlock/impulse events explicitly shown in the manufacturer guide, while withholding all unsupported angular advances, full-cycle counts and wheel speeds. ETA 2824-2 remains an identified Swiss-lever reference candidate without an invented dynamic event trace.

**C-01 remains chronograph + weekday + date only. No month indication. No CAD release, procurement, fabrication, assembly, merge or deployment is authorized.**
\n\n## 13. Source-boundary correction\n\nThe earlier draft incorrectly attributed four directional Co-Axial event illustrations to Omega Technical Guide pages 8–9. Those pages contain lubrication instructions. The four directional unlock/impulse illustrations are instead the generic Co-Axial principle sequence reproduced in George Daniels' *All in Good Time*, figures 5a–5d. They remain useful for understanding the general alternating impulse paths, but they are not an Omega 2500A-specific motion trace. WP-86 is revised accordingly. An Omega-specific full-cycle ledger remains unpopulated pending a calibre-specific dynamic source or controlled measurement.\n