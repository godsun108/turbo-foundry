# STEWARD C-01 — WP-85 Reference-Calibre Identity and Escapement Kinematic Evidence Gate

**Document ID:** C01-WP-85  
**Revision:** 0.1  
**Status:** Reference identities and component-level evidence reviewed; event-count and wheel-speed closure remain open  
**Branch:** `steward/c01-wp79-calendar-drive-correction-contract-v1`  
**Predecessors:** WP-80 through WP-84, WP-SQ-08, WP-SQ-10, WP-SMEP-003, WP-25  
**Scope:** Reference-calibre evidence reconciliation and a controlled path toward source-backed event ledgers. This is not a C-01 escapement selection or a geometry release.

## 1. Purpose

WP-85 establishes two named reference tracks:
- Omega Calibre 2500A Co-Axial, retaining its distinct component and wheel identities.
- ETA Calibre 2824-2 conventional Swiss lever, as a named manufacturer-documented reference candidate.

The package reconciles the Omega component nomenclature against the manufacturer parts tables, corrects a potential component conflation, and defines what can and cannot be concluded from the ETA technical communication.

WP-85 does not infer event counts from tooth counts, does not calculate wheel speeds, and does not transfer reference-calibre geometry into C-01.

## 2. Controlled C-01 scope

- C-01 remains a square automatic chronograph with weekday and date.
- Month indication and month mechanism are excluded.
- The 4 Hz / 28,800 vph value is a project target, not a measured C-01 result.
- The escapement architecture remains unselected.
- No CAD geometry, procurement, fabrication, assembly, merge or deployment is authorized.

## 3. Omega 2500A — component identity reconciliation

### 3.1 Manufacturer documentation

Primary source: Omega, *Technical Guide TG-19-C-001-E-H, Calibre 2500*, revision H, dated 29 September 2011. The guide distinguishes versions A/B (4 Hz) from C/D (3.5 Hz) and identifies the Co-Axial architecture generations. The parts comparison is on printed pages 4–5; the parts and assembly sequences continue through the exploded views and spare-parts lists.

Source: https://www.cousinsuk.com/PDF/categories/4435_Omega%202500A%2C2500B%2C2500C%2C2500D.pdf

### 3.2 Correct part-number distinctions

| Omega 2500A part | Manufacturer designation | Explicit data in manufacturer comparison table | Disposition |
|---|---|---|---|
| 722250030039 | Intermediate escape wheel | Pinion with 8 leaves | Confirmed part-level fact; not the Co-Axial escape pinion C |
| 722250030040 | Co-Axial wheel | Pinion diameter 1.999 mm | Confirmed part-level dimension; tooth/leaf count not stated in this table |
| 722250040010 | Pallet fork | Old-shape version for 2500A | Confirmed part identity |
| 72225001005707 | Pallet bridge | Shared 2500A/B/C part in this guide | Confirmed part identity |

The guide separately lists the intermediate escape wheel and the Co-Axial wheel. They are not interchangeable labels. The eight leaves belong to the pinion on part 30.039. Do not assign those eight leaves to the Co-Axial wheel 30.040 or to the functional label “escape pinion C” without an explicit cross-reference drawing.

### 3.3 Functional labels versus spare-part labels

WP-82/WP-83 use the functional description of the 2500A escapement:
- B — double coaxial wheel assembly;
- C — escape pinion within the Co-Axial escapement assembly;
- D — escape wheel within the Co-Axial escapement assembly;
- E — pallet fork;
- F/G/H — pallet stones;
- J — impulse stone;
- K — balance roller;
- L — impulse pin.

The manufacturer parts list separately identifies part 30.039 as the intermediate escape wheel and part 30.040 as the Co-Axial wheel. The current extracted textual evidence does not establish a complete one-to-one mapping from every functional letter to every spare-part number and arbor.

**Required control:** retain two namespaces until a manufacturer exploded-view callout or assembly drawing proves the mapping:
1. Functional labels A–L from the escapement description.
2. Manufacturer spare-part references 30.039, 30.040, 40.010, etc.

Do not merge them in the component register by name similarity.

### 3.4 Omega kinematic inputs still unresolved

| Element | Current evidence | Missing before WP-81 calculation |
|---|---|---|
| Intermediate escape wheel 30.039 | Its pinion has 8 leaves | Mating wheel identity/tooth count, arbor coupling and role in the final escapement path |
| Co-Axial wheel 30.040 | Pinion diameter 1.999 mm | Exact wheel and pinion tooth/leaf counts, arbor relation and per-half-cycle angular motion |
| Functional escape wheel D | Identified in the functional description; separate eight-tooth lubrication procedure appears in earlier guide evidence | Verified drawing cross-reference to part 30.040 and full angular event map |
| Functional escape pinion C | Identified in the functional description | Verified part mapping, tooth/leaf count and full angular event map |

The eight-tooth lubrication instruction previously recorded for the functional escape wheel D is a wheel-tooth fact only. It does not establish how far that wheel advances during each event or how many advancement events occur per balance cycle.

The 1.999 mm value is a pinion diameter, not a tooth count.

## 4. Swiss-lever reference candidate — ETA 2824-2

### 4.1 Manufacturer source

ETA, *Technical Communication CT 2824-2 FDE 481688 20*, dated 12 June 2015.

Source: https://myretrowatches.co.uk/wp-content/uploads/2023/03/ETA-2824-2.pdf

ETA's official product page: https://portal.eta.ch/en/mecaline/2824-2-2824-2-5.html

The manufacturer identifies the 2824-2 as a 4 Hz / 28,800 vibrations-per-hour automatic movement. Its technical communication contains a component list, component illustrations, and assembly sequences.

### 4.2 Source-backed component identities

The ETA component list identifies:
- Position 9 — escape wheel (article 7613226056473);
- Position 10 — intermediate wheel, assembled;
- Position 11 — third wheel;
- Position 12 — second wheel;
- Position 21 — pallet fork (article 7613226047174);
- Position 22 — jewelled pallet bridge;
- Position 23 — timed balance, regulated;
- Position 24 — balance bridge assembly.

The basic-movement assembly sequence places positions 9–13 into the movement base. The escapement assembly sequence separately identifies pallet fork position 21 and balance position 23. This gives us a manufacturer-traceable component family and assembly context.

### 4.3 Tooth-count evidence qualification

The ETA technical communication text extracted for this package does not state the escape wheel's tooth count. A secondary movement-archive reference reports 20 teeth for the ETA 2824-2 escape wheel, but that count is not elevated to a manufacturer-confirmed design input in this package.

Secondary reference: https://17jewels.info/movements/e/eta/eta-2824-2/

A manufacturer component illustration is useful for identity and shape, but a small exploded-view icon is not accepted as a validated tooth count. Before using 20 as an engineering input, obtain one of:
1. An ETA manufacturer drawing or parts specification that explicitly states the count;
2. A traceable high-resolution component image with all teeth individually countable and the exact part number confirmed; or
3. A measured, provenance-controlled reference component with a documented inspection method.

### 4.4 Why ETA 2824-2 is a useful reference, not a design template

It provides:
- a named conventional Swiss-lever calibre;
- manufacturer documentation for the escape wheel, pallet fork, balance and assembly context;
- a 4 Hz reference frequency matching the C-01 target frequency;
- a traceable basis for future event mapping.

It does not provide, in the evidence extracted so far:
- a complete angular trace through both half-cycles;
- verified wheel advancement per release;
- events per complete balance cycle under WP-SMEP-003 semantics;
- events per escape-wheel revolution;
- C-01 geometry, torque, energy, shock or package suitability.

The ETA reference is therefore accepted as a **reference-calibre candidate for further evidence extraction**, not as a selected C-01 architecture or a geometry source.

## 5. Comparative evidence register

| Evidence item | Omega 2500A Co-Axial | ETA 2824-2 Swiss lever |
|---|---|---|
| Named manufacturer calibre | Confirmed | Confirmed |
| 4 Hz reference | Confirmed | Confirmed |
| Escape-wheel component identity | Functional and spare-part identities available; crosswalk incomplete | Manufacturer position 9 identified |
| Pallet fork identity | Manufacturer part 40.010 and functional E | Manufacturer position 21 identified |
| Balance identity | Functional K/roller and balance parts identified | Manufacturer position 23 identified |
| Escape-wheel tooth count | Eight-tooth fact from earlier manufacturer lubrication procedure; exact part crosswalk still required | 20 reported by secondary archive; not manufacturer-confirmed here |
| Pinion count | Co-Axial C unresolved; 30.039 intermediate pinion has 8 leaves | Relevant wheel-train pinion data not yet extracted into escapement ledger |
| Complete event counts | Open | Open |
| Events per wheel revolution | Open | Open |
| Exact wheel speeds | Not calculated | Not calculated |
| C-01 package fit | Unknown | Unknown |
| C-01 energy/timekeeping | Unmeasured | Unmeasured |

## 6. Event-ledger construction contract

For each reference, use the WP-SMEP-003 schema and keep each independently rotating element separate.

Minimum event record evidence:
- named calibre and document revision;
- exact part number and functional role;
- arbor identity and rigidly coupled elements;
- cycle and half-cycle identifiers;
- ordered lock, unlock, release, impulse, drop/fall and detached-arc states;
- explicit wheel-angle positions before and after any advancement;
- source page/figure or measurement record for every angular value;
- event count per complete balance cycle;
- event count per full revolution of that same wheel;
- measurement uncertainty and review status.

Do not equate:
- beat with complete balance cycle;
- unlock with wheel advancement;
- release with impulse;
- impulse with one tooth;
- pinion leaf count with wheel tooth count;
- a component's name with a confirmed arbor relationship.

Only an explicit, source-backed or measured `wheel_advancement` record may contribute to the WP-SMEP-003 advancement count.

## 7. WP-81 and WP-25 release gate

WP-81 may calculate a wheel speed only when the wheel-specific inputs are approved:
- balance cycles per second;
- advancement events per complete cycle for that wheel;
- advancement events per revolution for that wheel.

WP-25 may then calculate the going-train path only after the relevant arbor, gear, coupling and mesh topology is evidenced. No compound ratio may be invented to bridge missing component mappings.

## 8. Acceptance criteria

- Omega 30.039 and 30.040 remain separate part identities.
- The eight-leaf pinion fact is assigned only to intermediate escape wheel 30.039.
- The 1.999 mm pinion diameter is not converted into a tooth count.
- Functional Omega labels C/D are not mapped to spare-part identities without source evidence.
- ETA 2824-2 is documented as a named Swiss-lever reference candidate.
- ETA component positions 9, 21, 22, 23 and 24 are traceable to the manufacturer technical communication.
- The 20-tooth claim remains secondary-source evidence until independently confirmed.
- No event count, events-per-revolution value, or wheel speed is inferred.
- WP-SMEP-003, WP-81 and WP-25 remain the existing engineering authorities.
- No escapement selection or geometry release is made.

## 9. Next work

1. Inspect the high-resolution Omega 2500 exploded views and assembly pages to establish the part-number-to-functional-label crosswalk, especially 30.039 versus 30.040.
2. Obtain a manufacturer-grade ETA 2824-2 escape-wheel detail or traceable physical reference to verify its tooth count.
3. Create separate source-backed half-cycle ledgers for ETA 2824-2 and Omega 2500A.
4. Use the existing WP-SMEP-003 validator; do not create a parallel event schema.
5. Close per-wheel event counts and angular advances only when source or measurement evidence supports them.
6. Feed verified values into WP-81 and WP-25.
7. Keep C-01 package/interface work downstream of that gate.

## 10. Sources

- Omega, *Technical Guide TG-19-C-001-E-H, Calibre 2500*, revision H, 29 September 2011, printed pages 1 and 4–6 and assembly/spare-parts sections. https://www.cousinsuk.com/PDF/categories/4435_Omega%202500A%2C2500B%2C2500C%2C2500D.pdf
- Omega, *Technical Guide TG-19-C-001-FDE, Calibre 2500A*, 6 July 2004, previously cited in WP-82/WP-83.
- ETA, *Technical Communication CT 2824-2 FDE 481688 20*, 12 June 2015. https://myretrowatches.co.uk/wp-content/uploads/2023/03/ETA-2824-2.pdf
- ETA official 2824-2 product page. https://portal.eta.ch/en/mecaline/2824-2-2824-2-5.html
- 17 Jewels movement archive, ETA 2824-2, secondary tooth-count reference. https://17jewels.info/movements/e/eta/eta-2824-2/

## 11. Disposition

WP-85 establishes ETA 2824-2 as a traceable Swiss-lever reference candidate and clarifies the Omega 2500A part-number distinction. It does not close either reference's complete event ledger, does not calculate wheel speeds, and does not select the C-01 escapement.

**C-01 remains chronograph + weekday + date only. No month indication. No CAD release, procurement, fabrication, assembly, merge or deployment is authorized.**
