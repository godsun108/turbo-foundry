# STEWARD C-01 — WP-89 Reference Evidence Acquisition and Measurement Execution

**Document ID:** C01-WP-89  
**Revision:** 0.1  
**Status:** Source acquisition review complete; documentary dimensions recorded; physical metrology not performed  
**Branch:** `steward/c01-wp79-calendar-drive-correction-contract-v1`  
**Predecessors:** WP-83 through WP-88, WP-SMEP-003, WP-SQ-08, WP-25, WP-81  
**Scope:** Acquisition, source qualification and measurement-readiness review for Omega 2500A and ETA 2824-2 reference escapements. No reference geometry is released into C-01.

## 1. Purpose and result

WP-89 executes the documentary source-acquisition portion of WP-88. It records newly located manufacturer technical-guide material, resolves a critical part-identity distinction in the Omega 2500A train, and determines which measurements are and are not supportable from currently available source material.

**Result:** Omega 2500A reference evidence is materially improved. A version-specific Co-Axial wheel spare-part reference and a pinion diameter are documented in the Omega technical guide. This is a documentary dimension, not a new measurement of a physical part. The guide does not establish the Co-Axial pinion leaf count, C/D fixed phase angle, tooth profile, or event advancement.

For ETA 2824-2, the manufacturer technical communication identifies the escape-wheel part but the available exploded illustration remains unsuitable for a reliable tooth count or angular metrology. The secondary 20-tooth claim remains unverified.

No physical components, calibrated inspection images or manufacturer CAD files were available in this execution. No image-derived tooth counts or angular measurements were accepted.

## 2. Newly acquired Omega source

### 2.1 Source identity

- Manufacturer: OMEGA SA, World Service Organization
- Document: Technical Guide, GT-19-C-001-E
- Revision: H
- Date shown: 29 September 2011
- Calibre family: 2500, with version-specific 2500A/B/C/D tables
- Relevant sections: version differences (printed pages 4–6), exploded views (printed pages 7–15), spare-parts lists (printed pages 16–20)
- Source copy: https://myretrowatches.co.uk/wp-content/uploads/2024/01/Omega-calibre-2500A2500B2500C2500D.pdf
- Additional searchable copy: https://mccawcompany.com/wp-content/uploads/2020/04/omega_2500abc.pdf

The guide is an Omega-branded technical document hosted by third parties. It is treated as manufacturer-origin technical content, while the hosting and file provenance remain third-party. A directly supplied Omega archive original would improve chain-of-custody confidence.

### 2.2 Version-specific Co-Axial wheel identity and dimension

The version-differences table identifies the 2500A Co-Axial wheel as:

- Spare-part reference: **722250030040**
- Listed dimension: **Ø pinion = 1.999 mm**

The same table lists the 2500B Co-Axial wheel with the same listed pinion diameter, while 2500C and 2500D entries list a different diameter (2.119 mm). Therefore, the 2500A value must remain attached to the 2500A part reference and must not be generalized across all 2500 variants.

**Permitted conclusion:** The Omega technical guide provides a documentary pinion-diameter value of 1.999 mm for the 2500A Co-Axial wheel spare-part reference 722250030040.

**Not permitted:** Treating 1.999 mm as a measured value from a physical component; deriving the C pinion leaf count, pitch, module, tooth profile, center distance, angular phase or event advancement from this diameter alone.

### 2.3 Critical distinction: Co-Axial wheel versus intermediate escape wheel

The same version-differences table separately identifies:

- **Intermediate escape wheel**, 2500A spare-part reference 722250030039; its pinion is listed as **8 leaves**.
- **Co-Axial wheel**, 2500A spare-part reference 722250030040; its pinion diameter is listed as **1.999 mm**, but no leaf count is stated in that row.

These are distinct parts and must not be conflated. The eight-leaf statement belongs to the intermediate escape wheel 30.039, not to the Co-Axial escape pinion C contained in double Co-Axial wheel B. This resolves a potential evidence-attribution error: the 8-leaf value must never be assigned to C.

The 2500A escapement functional description continues to identify double Co-Axial wheel B as escape pinion C solidary with escape wheel D. C and D remain one rigid rotating assembly with separate functional contact paths.

### 2.4 Exploded views

The technical guide's exploded views provide assembly context and part positioning. They are not accepted as quantitative tooth-profile or angular metrology sources unless a specific view is independently shown to be dimensioned, orthographic and calibrated at the relevant plane.

The parts list is useful for traceable part identity and the 1.999 mm pinion-diameter statement. It does not provide a complete C/D tooth geometry package.

## 3. ETA 2824-2 source status

### 3.1 Manufacturer part identity

The ETA CT 2824-2 technical communication FDE 481688 20 (12 June 2015) identifies component position 9 as the escape wheel, article **7613226056473**. The same component identity is used in ETA family documentation, including the 2834-2 communication.

- ETA 2824-2 technical communication: https://myretrowatches.co.uk/wp-content/uploads/2023/03/ETA-2824-2.pdf
- ETA 2834-2 technical communication: https://myretrowatches.co.uk/wp-content/uploads/2023/03/ETA-2834-2.pdf

The 2834-2 communication explicitly lists position 9, component number 705, CS number 30.040.00, article number 7613226056473, and the designation “Escape wheel.” This independently supports part identity within the family, not a tooth count.

### 3.2 Tooth-count and drawing assessment

The currently available manufacturer technical communication illustration is too small to resolve every escape-wheel tooth boundary reliably. It is therefore not a countable drawing and is not accepted for tooth-count or angular-position extraction.

A secondary technical reference states 20 teeth and a five-second wheel revolution. These values remain a **secondary hypothesis only**. They are not manufacturer-confirmed and must not enter WP-SMEP-003 or WP-81 as accepted inputs.

No manufacturer-issued dimensioned ETA escape-wheel drawing or sufficiently high-resolution, calibrated orthographic image was acquired in this execution.

## 4. Source-to-claim matrix

| Claim | Evidence acquired | Status | Permitted use |
|---|---|---|---|
| Omega 2500A Co-Axial wheel part reference | Omega GT-19-C-001-E Rev H version table | Documentary source-backed | Part identity tracking |
| Omega 2500A Co-Axial pinion diameter 1.999 mm | Same version table | Documentary dimension; not independently measured | Reference metadata only |
| Omega 2500A intermediate escape wheel 30.039 pinion has 8 leaves | Same version table | Documentary source-backed | Intermediate-wheel identity only |
| Omega Co-Axial escape pinion C leaf count | No qualifying source | Open | No model input |
| Omega C/D fixed phase angle | No qualifying dimension or measurement | Open | No model input |
| Omega C/D event advancement per event | No accepted event trace | Open | No model input |
| ETA 2824-2 escape-wheel part 7613226056473 | ETA technical communication | Manufacturer part identity | Part tracking |
| ETA 2824-2 escape-wheel tooth count | No qualifying manufacturer drawing or calibrated part image | Open; 20-tooth secondary hypothesis | No model input |
| ETA event/contact angular trace | No qualifying source | Open | No model input |

## 5. Measurement execution decision

No quantitative image metrology was performed because the acquired source images do not provide the required combination of part identity, calibrated scale, orthographic view, resolvable feature boundaries and repeatability.

The following are therefore **not measured**:

- Omega Co-Axial pinion C leaf count
- Omega escape wheel D tooth geometry beyond the prior limited source evidence
- C-to-D angular phase
- Omega event angles or angular advancement per event
- ETA escape-wheel tooth count
- ETA entry/exit event angles
- Any reference escapement wheel RPM

The 1.999 mm Omega value is a documentary manufacturer-guide dimension, not a result of image processing or caliper measurement.

## 6. Controlled data updates required

When integrating this evidence into the reference ledger and evidence register:

1. Add Omega 2500A Co-Axial wheel reference 722250030040 as the identity of the complete double Co-Axial wheel spare part, retaining the functional labels B/C/D separately.
2. Record 1.999 mm as the source-stated pinion diameter for the 2500A version only, with source revision and page/table reference.
3. Record 722250030039 as the separate intermediate escape wheel and its 8-leaf pinion as belonging only to that component.
4. Explicitly mark Co-Axial pinion C leaf count as unknown; do not copy the intermediate wheel's 8-leaf count into C.
5. Keep ETA 7613226056473 as the manufacturer-identified escape wheel, with tooth count unresolved.
6. Keep secondary 20-tooth data out of accepted event-ledger inputs.
7. Use WP-SMEP-003 as the sole event-ledger schema, WP-81 for exact-rational event/rate calculations and WP-25 for train topology/ratios. Do not create a parallel schema or solver.

## 7. Next evidence acquisition actions

Priority order:

**A. Omega 2500A**
- Obtain a directly sourced Omega original or higher-resolution copy of GT-19-C-001-E Rev H.
- Obtain a traceable physical Co-Axial wheel 722250030040 or a dimensioned manufacturer drawing showing the C and D features, tooth/leaf counts and their relative phase.
- Obtain a separate traceable intermediate escape wheel 722250030039 only if it is needed to resolve its interface with the train; do not substitute it for the Co-Axial wheel.
- If a physical component becomes available, inspect under WP-88 with calibrated same-plane imaging and independent count review.

**B. ETA 2824-2**
- Obtain a manufacturer-issued dimensioned drawing for escape wheel 7613226056473, if available.
- Otherwise obtain an identity-confirmed physical part and calibrated plan-view imagery under WP-88.
- Obtain a traceable event/functional reference sufficient to establish entry/exit contacts and actual angular advancement. Tooth count alone is insufficient.

## 8. Release boundary

WP-89 closes documentary source acquisition for the Omega 2500A Co-Axial wheel identity and its 1.999 mm pinion-diameter statement. It also clarifies that the 8-leaf statement belongs to the distinct intermediate escape wheel, not the Co-Axial escape pinion C.

It does **not** close escapement kinematics, event counts, event advancement, RPM, ETA tooth count or C-01 going-train ratios.

No escapement is selected. No reference geometry is transferred to C-01. No C-01 geometry is released. No procurement, fabrication, assembly, merge or deployment is authorized.
