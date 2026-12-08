# STEWARD C-01 — WP-90 Omega Co-Axial Wheel Geometry Reconstruction Assessment

**Document ID:** C01-WP-90  
**Revision:** 0.1  
**Status:** Documentary geometry assessment complete; parametric reconstruction blocked by missing dimensional evidence  
**Branch:** `steward/c01-wp79-calendar-drive-correction-contract-v1`  
**Predecessors:** WP-83 through WP-89, WP-88 acquisition protocol, WP-SMEP-003, WP-81, WP-25  
**Reference target:** Omega calibre 2500A, Co-Axial wheel spare-part reference 722250030040  
**Scope:** Determine what can be reconstructed from available manufacturer-origin technical diagrams and part data; define the minimum dimensional evidence needed for a valid parametric model. No production geometry or escapement selection.

## 1. Executive result

WP-90 reviews the Omega 2500A manufacturer-origin technical guide TG-19-C-001-FDE, revision B, dated 6 July 2004, and the later family guide GT-19-C-001-E, revision H, dated 29 September 2011.

The sources establish:
- The functional Co-Axial assembly: double wheel B contains escape pinion C solidary with escape wheel D.
- The 2500A Co-Axial wheel spare-part reference: 722250030040.
- A later guide's documentary pinion diameter for the 2500A Co-Axial wheel: 1.999 mm.
- The original 2500A guide's eight-repeat instruction for lubricating every tooth of the escape wheel D, supporting an eight-tooth count for D.
- The pinion lubrication procedure is separate and does not specify C's total leaf count.
- The guide includes functional and assembly illustrations, but they are not dimensioned manufacturing drawings.

**Reconstruction decision: BLOCKED.** The available drawings do not provide sufficient dimensional geometry to reconstruct C and D as accurate, manufacturable tooth profiles or to establish their relative angular phase. The 1.999 mm pinion diameter is one documentary scalar dimension and cannot uniquely determine the pinion geometry.

No CAD faces, STEP solid, involute profile, tooth count for C, center distance, root form, addendum, dedendum, pressure angle, tooth thickness, axial stack, or C/D phase have been inferred or generated.

## 2. Source register and provenance

### S1 — Omega 2500A technical guide

- Issuer: OMEGA SA, World Service Organization
- Document: TG-19-C-001-FDE
- Revision: B
- Date: 6 July 2004
- Calibre: 2500A
- Source copy: https://myretrowatches.co.uk/wp-content/uploads/2024/01/Omega-calibre-2500A.pdf
- Independently located copy: https://boley.de/downloads/1ece3e416fd4423892bf2573756b92d1/OMEGA-2500.pdf
- Relevant printed pages: 7 (Co-Axial diagram and description), 8–9 (functional event diagrams), 10 (assembly positioning), 11–12 (escapement lubrication instructions).

The source is Omega-branded manufacturer technical content hosted by third parties. The copies are useful technical references, but the hosting chain is not an Omega-controlled archive. Record this provenance qualification in any evidence record.

### S2 — Omega 2500 family technical guide

- Issuer: OMEGA SA, World Service Organization
- Document: GT-19-C-001-E
- Revision: H
- Date: 29 September 2011
- Source copy: https://www.cousinsuk.com/PDF/categories/4435_Omega%202500A%2C2500B%2C2500C%2C2500D.pdf
- Relevant printed pages: 4–6 (version differences), 7–15 (assembly), 16–20 (spare-parts lists).

The guide is manufacturer-origin content distributed through a third-party supplier. It is useful for part identity and the stated version-specific diameter; it is not a native CAD drawing.

## 3. Geometry-bearing evidence

### 3.1 Functional architecture — S1, printed page 7

The Omega guide identifies:
- A: intermediary wheel
- B: double Co-Axial wheel
- C: escape pinion
- D: escape wheel
- E: pallet fork
- F, G, H: ruby pallet stones
- K: balance roller
- J: ruby impulse stone
- L: ruby impulse pin

The English description states that B is composed of escape pinion C and escape wheel D. The French description uses “solidaire,” confirming C is solidary with D.

**Model constraint:** C and D belong to one rigid-body assembly. They share one angular displacement and angular velocity, with a fixed relative phase. Their separate functional contact surfaces remain distinct.

Figure 1.1 is an isometric functional diagram. It is useful for component identification and architecture, not quantitative measurement. It does not define tooth profile, tooth count for C, diameters, center distance, axial offsets, or phase angle.

### 3.2 Functional event figures — S1, printed pages 8–9

Figures 2.1–2.4 describe the general Co-Axial operating sequence:
- balance roller unlocks at entry pallet F;
- direct impulse occurs through escape wheel D and impulse stone J;
- balance roller unlocks at exit pallet H;
- lever-mediated impulse occurs through pinion C and impulse stone G.

These diagrams are functional principle illustrations. They are not dimensioned angular traces and do not specify the measured wheel advancement associated with each event.

### 3.3 Assembly illustrations — S1, printed page 10; S2, printed page 10

The assembly instructions show the Co-Axial wheel being positioned, followed by the pallet fork and pallet bridge. The guide emphasizes correct pivot seating and screw order.

The assembly illustrations establish component placement and assembly sequence. They do not provide a dimensioned orthographic view or sufficient resolution for quantitative reconstruction.

### 3.4 Escape-wheel tooth count — S1, printed page 11

The Omega 2500A lubrication instruction states that a small amount of lubricant is placed on the tip of one escape-wheel tooth, the escapement is advanced by one tooth, and the operation is repeated eight times so that all teeth are lubricated.

**Accepted documentary inference:** escape wheel D has eight teeth in this 2500A reference configuration.

This statement applies to the escape wheel D. It does not establish the leaf count of pinion C. It also does not establish how many teeth advance per balance half-cycle or complete oscillation.

### 3.5 Pinion C — S1, printed page 12

The separate pinion lubrication instruction places lubricant on the tips of two pinion teeth and advances the escapement three or four teeth between applications. This is a lubrication procedure, not a total leaf-count statement.

**C leaf count remains unknown.** Do not treat the two lubricated tips, the 3–4 tooth movement, or the 1.999 mm diameter as a complete count.

### 3.6 Version-specific diameter — S2, printed page 5

The 2500A version-differences table identifies:
- Co-Axial wheel reference 722250030040
- Pinion diameter Ø = 1.999 mm

The same table lists 2.119 mm for the 2500C and 2500D versions. Keep 1.999 mm bound to the 2500A part reference; do not generalize it across the 2500 family.

The dimension is documentary source data, not a physical measurement in this work package. The guide does not state in the table whether the diameter is measured over tips, roots, a specified reference circle, or another pinion datum. That definition must be obtained before using the number as a profile constraint.

## 4. Component identity controls

| Item | Identity / evidence | Status |
|---|---|---|
| Complete double Co-Axial wheel B | 2500A spare part 722250030040 | Manufacturer-guide part reference |
| Escape pinion C | Functional feature of B | C leaf count and profile unknown |
| Escape wheel D | Functional feature of B | Eight teeth supported by S1 lubrication procedure |
| Intermediate escape wheel | Separate part 722250030039 | Not part of B; its pinion is separately specified as eight leaves in S2 |
| Co-Axial wheel pinion diameter | Ø 1.999 mm for 2500A in S2 | Documentary dimension; datum definition not given |

**Critical exclusion:** the eight leaves stated for intermediate escape wheel 722250030039 must never be assigned to pinion C. The intermediate escape wheel is a separate train component.

## 5. Parametric reconstruction readiness matrix

| Geometry parameter | Available evidence | Reconstruction state |
|---|---|---|
| Rigid coupling of C and D | S1 functional description | Established |
| D tooth count | S1 eight-repeat lubrication instruction | 8, documentary inference |
| C leaf count | No total-count specification | Unknown |
| C pinion diameter | S2 Ø 1.999 mm, datum unspecified | Documentary scalar only |
| D outside / root diameter | No dimensioned source | Unknown |
| C tooth profile | No dimensioned source | Unknown |
| D tooth profile | No dimensioned source | Unknown |
| Pressure angle / generating geometry | No dimensioned source | Unknown |
| Tooth thickness / backlash | No dimensioned source | Unknown |
| C-to-D axial stack | No dimensioned source | Unknown |
| C-to-D angular phase | No dimensioned source | Unknown |
| Pivot diameters and lengths | No qualifying component drawing in reviewed source | Unknown |
| Endshake / running clearance | No qualifying dimension in reviewed source | Unknown |
| Contact surface geometry | Functional diagrams only | Qualitative only |
| Event angular advancement | No quantitative trace | Unknown |

## 6. Why the current source cannot produce valid CAD

A pinion diameter alone does not define a gear. At minimum, a reproducible tooth profile requires the tooth count and the applicable generating geometry or a directly measured profile. A usable physical assembly model also requires the wheel's profile, relative phase, axial arrangement, arbor/pivot datums and tolerances.

The isometric and assembly figures cannot safely be scaled because:
- no calibrated dimension is provided in the plane of the illustrated gear;
- perspective and illustration simplification are uncontrolled;
- individual tooth boundaries are not consistently resolved;
- the drawing does not define profile curves or manufacturing tolerances;
- the functional event diagrams are not mechanical drawings.

Therefore, tracing these images into CAD would create an illustrative model, not a validated reconstruction. WP-90 expressly prohibits promoting such a trace into the existing OpenCascade geometry acceptance workflow.

## 7. Minimum evidence needed to unblock reconstruction

### Route A — Manufacturer drawing

Obtain a manufacturer-issued drawing or controlled service drawing for 722250030040 that provides, at minimum:
- dimensioned orthographic plan and elevation views;
- explicit definition of the 1.999 mm pinion diameter datum;
- C leaf count and D tooth count;
- C and D pitch/reference diameters or full tooth-profile definition;
- tooth thickness and profile/root form;
- relative angular phase of C and D;
- axial offsets, component thicknesses and arbor/pivot datums;
- tolerances for the relevant dimensions.

A drawing that only repeats the 1.999 mm diameter does not unblock full reconstruction.

### Route B — Traceable physical component

Acquire an identity-confirmed 2500A Co-Axial wheel 722250030040 with provenance. Under WP-88:
- preserve the original component and source packaging;
- capture calibrated perpendicular views of both wheel systems;
- obtain multiple angular views if one feature masks another;
- use calibrated optical metrology or a suitable microscope/3D optical measurement system;
- record C leaf count and D tooth count independently;
- measure tooth profiles, diameters, axial heights, pivots and relative phase;
- record uncertainty and independent reviewer agreement.

Do not disassemble, polish, clean, alter or otherwise risk the reference component solely for imaging. Any destructive or invasive metrology would require separate authorization and conservation review.

## 8. CAD admission gates

No new CAD geometry may be admitted until all applicable gates pass:

- **G1 — identity:** exact 2500A part identity and provenance verified.
- **G2 — dimensional source:** drawing or physical measurement has defined datums and calibrated scale.
- **G3 — profile evidence:** C and D profiles are measured or manufacturer-defined; no profile is synthesized from diameter alone.
- **G4 — assembly relationship:** C/D rigid coupling, axial stack and relative phase are evidenced.
- **G5 — uncertainty and review:** independent measurement/review and tolerances recorded.
- **G6 — geometry validation:** only then create parametric CAD and run the existing OpenCascade face/solid/STEP acceptance process.

A CAD face-validity or STEP round-trip pass proves that the authored CAD is topologically exchangeable; it does not prove that the geometry matches an Omega component. Geometric fidelity must be independently validated against the accepted source measurements.

## 9. Disposition and next work

**WP-90 disposition: documentary assessment complete; full geometry reconstruction blocked.**

The next productive action is not to create speculative gear profiles. It is to secure a traceable 722250030040 reference component or a dimensioned manufacturer drawing. In parallel, obtain Omega confirmation of the datum definition for Ø 1.999 mm and whether a detailed C/D geometry drawing exists.

Open quantities remain: C leaf count, C and D profile geometry, C/D phase, axial stack, pivot geometry, tolerances and measured event advancement.

C-01 scope remains unchanged: square automatic chronograph, central chronograph seconds, independent running seconds, 30-minute and 12-hour totalizers, weekday and date. No month indication in C-01; month-window concept remains separate as C-01M.

No escapement is selected. No geometry is released to C-01. No procurement, fabrication, assembly, merge or deployment is authorized.
