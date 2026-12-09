# STEWARD C-01 — WP-87 Escapement Drawing Metrology and Event Evidence Plan

**Document ID:** C01-WP-87  
**Revision:** 0.1  
**Status:** Evidence plan; no angular measurements accepted; no wheel-speed closure  
**Branch:** `steward/c01-wp79-calendar-drive-correction-contract-v1`  
**Predecessors:** WP-80 through WP-86, WP-SQ-08, WP-SQ-10, WP-SMEP-003, WP-25  
**Scope:** Establish a traceable path from manufacturer drawings and reference-calibre inspection to event-angle evidence. Correct source attribution and prevent false precision from exploded diagrams.

## 1. Purpose

WP-87 converts the remaining escapement unknowns into an evidence acquisition and metrology plan. It does not manufacture angular data from schematic drawings, count tiny illustrated teeth where they are not individually resolvable, or infer a complete event sequence from a parts list.

Two reference tracks remain distinct:
- Omega 2500A Co-Axial: one rigid double Co-Axial assembly B, with pinion C solidary with escape wheel D; separate functional contact paths, shared assembly angular velocity.
- ETA 2824-2 Swiss lever: conventional escape wheel, pallet fork and balance, with no reference-specific event-angle trace yet accepted.

## 2. Source-attribution correction carried forward

Omega Technical Guide TG-19-C-001-FDE (6 July 2004) printed page 7 contains the Co-Axial architecture description. It identifies double wheel B as composed of escape pinion C solidary with escape wheel D. It also states the pallet bridge positions the Co-Axial wheel and pallet fork.

The same Omega guide's printed pages 8 and 9 are escapement lubrication instructions:
- page 8: lubricate the escape wheel tooth tips, advancing one tooth at a time; repeat eight times;
- page 9: pinion lubrication instructions, including two lubricated tooth tips and a 3–4 tooth movement instruction.

Those are not the four dynamic event figures. The generic clockwise/counter-clockwise Co-Axial unlock and impulse sequence is illustrated in George Daniels' *All in Good Time*, figures 5a–5d. Those illustrations explain the general principle, but are not a validated Omega 2500A dynamic trace.

WP-86 has been amended to distinguish these sources. Any downstream work must preserve this distinction.

## 3. Source-backed facts and limits

### 3.1 Omega 2500A

Primary technical-guide source:
https://myretrowatches.co.uk/wp-content/uploads/2024/01/Omega-calibre-2500A.pdf

Accepted facts:
- 4 Hz / 28,800 A/h reference specification for calibre 2500A.
- Co-Axial escapement component description: intermediary wheel A; double Co-Axial wheel B; escape pinion C solidary with escape wheel D; pallet fork E; stones F/G/H; roller K; impulse stone J; impulse pin L.
- Escape wheel lubrication procedure repeated eight times until all teeth are lubricated. This is accepted as an eight-tooth count for the wheel described by that procedure.
- Separate pinion lubrication instruction does not disclose the total pinion leaf count.
- Parts list distinguishes intermediate escape wheel 30.039 from Co-Axial wheel 30.040.
- The guide's general assembly instruction says the pallet bridge positions the Co-Axial wheel and pallet fork.

Limits:
- The parts list does not by itself establish a complete functional-letter-to-spare-part-number crosswalk.
- The eight-tooth fact does not establish the number of advancements per complete balance cycle.
- No full unwrapped angular trace is supplied.
- No exact fixed phase angle between the C and D tooth systems is supplied in the extracted text.
- No wheel speed is calculated.

### 3.2 ETA 2824-2

Manufacturer technical communication:
https://myretrowatches.co.uk/wp-content/uploads/2023/03/ETA-2824-2.pdf

Accepted facts:
- 4 Hz / 28,800 A/h.
- Escape wheel position 9, article 7613226056473.
- Pallet fork position 21, article 7613226047174.
- Timed balance position 23, article 7613226083547.
- ETA component illustration and assembly order establish component identity and assembly context.

Limits:
- The extracted manufacturer component list does not state the escape-wheel tooth count.
- The parts illustration is not accepted as a countable high-resolution tooth drawing.
- A 20-tooth claim found in secondary sources remains unverified as a manufacturer-confirmed value.
- No complete ETA 2824-2 entry/exit angular event trace has been accepted.
- No speed closure is calculated.

## 4. Drawing metrology protocol

Any future angular extraction from a drawing or photograph must include:

1. **Identity:** exact calibre, part number, revision, source, and page/figure.
2. **Image provenance:** original PDF or photograph, resolution, crop coordinates, and unmodified source file hash where available.
3. **Scale:** at least one manufacturer dimension in the same plane as the feature being measured; do not infer scale from page dimensions or screen pixels alone.
4. **Projection:** establish whether the view is plan, elevation, section, perspective, or exploded; perspective drawings are not accepted for direct angular measurement.
5. **Datum:** identify the true arbor center and a fixed angular datum.
6. **Feature identity:** distinguish tooth tips, locking faces, impulse faces, pinion leaves, pivots, and jewels.
7. **Uncertainty:** report pixel/edge selection uncertainty, scale uncertainty, and resulting angular uncertainty.
8. **Review:** independent second-pass review of the selected edges and center.
9. **Status:** classify as visual estimate, measured reference part, manufacturer dimension, or validated CAD geometry. These are not interchangeable evidence grades.
10. **Traceability:** store raw observations separately from derived values; retain the calculation script and input record.

No drawing-derived angle is accepted unless the scale, projection, datum and uncertainty are all explicit.

## 5. Required Omega evidence acquisition

### 5.1 Rigid assembly and phase

- Obtain the clearest manufacturer drawing or exploded view that shows both functional tooth systems C and D on assembly B.
- Confirm whether the drawing provides an orthographic view suitable for phase measurement.
- Identify the common arbor axis and any assembly indexing/keying feature.
- If the drawing is only schematic or exploded, do not measure phase from it.
- If no manufacturer angular dimension exists, phase can only be established by inspecting a confirmed physical reference component or a dimensionally controlled 3D scan.

### 5.2 Event trace

For a confirmed Omega 2500A reference movement or component assembly:
- Identify stable locking state on entry side.
- Record balance direction and unlock contact.
- Record the first post-release contact state.
- Record direct impulse contact between D and J.
- Record subsequent locked state.
- Record opposite-direction unlock at H.
- Record C-to-G impulse contact.
- Record the following locked state.
- Capture continuous angular position of assembly B throughout the sequence, not just isolated still frames.

The event ledger must distinguish the contact event from the wheel's measured angular advancement. Only measured or source-dimensioned unwrapped angular deltas may be entered as `wheel_advancement`.

### 5.3 Count reconciliation

The eight-tooth count for D can be checked against a confirmed physical wheel, but must not be used as a substitute for a measured advancement angle. The total leaf count of C must be counted or documented separately. Both systems are rigidly coupled, so their tooth pitches differ while their angular displacement is shared.

## 6. Required ETA 2824-2 evidence acquisition

Preferred evidence, in descending order:
1. ETA manufacturer drawing or parts specification explicitly stating escape-wheel tooth count and geometry.
2. Confirmed part 7613226056473 photographed or scanned at sufficient resolution to count every tooth.
3. Controlled inspection of a provenance-confirmed ETA 2824-2 reference movement with the escape wheel removed and documented.

For a physical inspection:
- record calibre and movement serial/reference provenance where available;
- photograph the part before removal and after cleaning;
- capture face-on image with calibrated scale in the same plane;
- count each tooth once using a numbered overlay stored separately from the raw image;
- perform an independent second count;
- report any obscured, damaged or ambiguous tooth;
- record wheel thickness, outside diameter and pivot/arbor dimensions only if measured with suitable instruments;
- do not use secondary web claims as the inspection result.

### 6.1 ETA event trace

A reference-specific Swiss-lever ledger requires:
- entry pallet lock and unlock;
- escape-wheel tooth release and advancement;
- impulse face contact and impulse interval;
- drop/fall and exit pallet lock;
- reverse balance motion and exit-side unlock;
- second impulse and subsequent entry-side lock;
- angular position of the escape wheel at every event;
- clear distinction between balance beat and complete balance cycle.

The ETA parts list and exploded view are not sufficient to populate these transitions.

## 7. Event and kinematic data contract

Use the existing WP-SMEP-003 event ledger and WP-81 exact rational helper. Do not create a second validator.

For each advancement event:
- identify the rotating component or rigid assembly;
- identify its arbor/assembly relationship;
- record cycle and half-cycle;
- record unwrapped angle before and after;
- record sign convention and datum;
- attach evidence ID and source revision;
- retain uncertainty separately from the nominal angle.

For Omega, C and D must resolve to one rigid assembly rotation. The event ledger may identify C-side and D-side contacts separately, but any advancement angle belongs to assembly B and is not duplicated as two independent wheel advances.

For ETA, escape wheel 9 is an independent rotating wheel in the conventional train.

Do not calculate speed until all three quantities are independently supported:
- advancement events per complete balance cycle;
- net angular advance per complete cycle;
- consistent event count per full revolution under the same event convention.

## 8. Work-package gate matrix

| Gate | Omega 2500A | ETA 2824-2 |
|---|---|---|
| Component identity | Source-backed | Source-backed |
| Rigid-body/arbor model | C and D solidary within B | Escape wheel independently rotating |
| Wheel tooth count | D: 8 from manufacturer lubrication instruction; C: open | Open; 20 remains secondary claim |
| Complete dynamic event sequence | Generic Co-Axial principle only; Omega-specific trace open | Open |
| Angular datum and measured positions | Open | Open |
| Events per balance cycle | Open | Open |
| Events per revolution | Open | Open |
| Exact wheel speed | Not calculated | Not calculated |
| C-01 architecture selection | Not selected | Not selected |

## 9. Acceptance criteria

- Source attribution distinguishes Omega's technical-guide component description from Daniels' generic Co-Axial event illustrations.
- Omega C and D remain one rigidly coupled rotating assembly.
- C-side and D-side contact identities remain distinct.
- Omega's eight-tooth evidence is assigned only to the escape wheel described by the lubrication instruction.
- No pinion C tooth count is inferred.
- ETA's 20-tooth value remains unverified until manufacturer evidence or controlled inspection.
- No angular measurement is accepted from an unscaled, perspective, schematic or insufficient-resolution drawing.
- WP-SMEP-003 remains the only event-ledger validator.
- WP-81 and WP-25 remain the only existing exact-rational event and train calculation authorities.
- No wheel speed is calculated from unsupported event conventions.
- No escapement selection, geometry release, procurement, fabrication, assembly, merge or deployment occurs.

## 10. Next executable engineering step

The highest-value next step is a controlled reference-part evidence acquisition, not another speculative calculation:
1. Locate a confirmed Omega 2500A double Co-Axial assembly or a sufficiently detailed manufacturer drawing.
2. Locate a confirmed ETA 2824-2 escape wheel, part 7613226056473, or an authoritative high-resolution drawing.
3. Capture calibrated, face-on imagery or dimensional inspection records.
4. Establish component centers, tooth/leaf counts, and angular datums.
5. Build measured half-cycle event ledgers under WP-SMEP-003.
6. Run the existing exact-rational calculations only after those ledgers pass review.

## 11. Sources

- Omega, *Technical Guide TG-19-C-001-FDE, Calibre 2500A*, 6 July 2004, printed page 7 for the Co-Axial component description and rigid coupling; printed pages 8–9 for lubrication instructions. https://myretrowatches.co.uk/wp-content/uploads/2024/01/Omega-calibre-2500A.pdf
- ETA, *Technical Communication CT 2824-2 FDE 481688 20*, 12 June 2015, component list and assembly illustrations. https://myretrowatches.co.uk/wp-content/uploads/2023/03/ETA-2824-2.pdf
- George Daniels, *All in Good Time: Reflections of a Watchmaker* (2013), figures 5a–5d, generic Co-Axial principle reference; not an Omega 2500A-specific dynamic trace.
- Omega, *Technical Guide TG-19-C-001-E-H, Calibre 2500*, revision H, 29 September 2011, parts comparison; distinguishes intermediate escape wheel 30.039 and Co-Axial wheel 30.040. https://www.cousinsuk.com/PDF/categories/4435_Omega%202500A%2C2500B%2C2500C%2C2500D.pdf

## 12. Disposition

WP-87 defines the metrology and evidence path needed to replace schematic interpretation with traceable angular data. The source review confirms the Omega C/D rigid coupling and Omega's eight-tooth escape-wheel lubrication procedure, but it does not provide a complete Omega 2500A event-angle trace. ETA 2824-2 component identity is manufacturer-documented, while the 20-tooth claim and its dynamic event sequence remain unverified. No escapement speed or C-01 geometry is released.

**C-01 remains chronograph + weekday + date only. No month indication. No CAD release, procurement, fabrication, assembly, merge or deployment is authorized.**
