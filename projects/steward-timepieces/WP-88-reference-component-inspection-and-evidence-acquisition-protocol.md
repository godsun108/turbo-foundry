# STEWARD C-01 — WP-88 Reference-Component Inspection and Evidence Acquisition Protocol

**Document ID:** C01-WP-88  
**Revision:** 0.1  
**Status:** Controlled acquisition protocol; no physical inspection performed; no new angular measurements accepted  
**Branch:** `steward/c01-wp79-calendar-drive-correction-contract-v1`  
**Predecessors:** WP-83 through WP-87, WP-SMEP-003, WP-SQ-08, WP-25, WP-81  
**Scope:** Documentary and software-side preparation for acquiring traceable reference-component evidence. No escapement selection, copied geometry, numeric speed closure, CAD release, procurement, fabrication or assembly.

## 1. Purpose and release boundary

WP-88 defines the minimum evidence package required before a reference escapement component can be treated as a measurable kinematic input. It converts WP-87's metrology plan into an acquisition workflow, acceptance gates and a controlled inspection record.

This package does not assert that a physical Omega 2500A or ETA 2824-2 component is in hand, that any component has been photographed or measured, or that any missing tooth count or event angle has been resolved.

C-01 remains a square automatic chronograph with weekday and date only. Month indication is excluded from C-01; any month-window concept belongs to a separate C-01M variant. No reference calibre geometry is transferred into C-01.

## 2. Controlled reference tracks

### 2.1 Omega Calibre 2500A Co-Axial

- Preserve manufacturer functional labels A–L separately from spare-part numbers.
- The functional description identifies double Co-Axial wheel B as escape pinion C solidary with escape wheel D.
- C and D are one rigid rotating assembly: one angular position and one angular velocity, with a fixed relative phase that has not yet been measured.
- Their functional contact paths remain distinct. Do not model C and D as independently rotating arbors or assign separate RPM values.
- The Omega guide's eight-repeat escape-wheel lubrication instruction supports an eight-tooth count for the wheel addressed by that instruction. It does not establish tooth advancement per event or events per balance cycle.
- The separate page 9 pinion lubrication instruction is not a total leaf-count statement.
- Do not map functional C/D to a spare-part number unless a manufacturer drawing explicitly cross-references the callouts.

### 2.2 ETA Calibre 2824-2 Swiss lever

- ETA's technical communication identifies the escape wheel as component position 9, article 7613226056473, and the pallet fork and balance in the component list.
- The inspected manufacturer illustration is not accepted as a countable tooth drawing.
- A 20-tooth escape-wheel claim appears in secondary technical references, but has not been confirmed by a manufacturer tooth-count specification or a calibrated inspection. Keep it marked **secondary / unverified**.
- The ETA official product page confirms calibre-level specifications, including 4 Hz / 28,800 vibrations per hour; this is reference-calibre data, not a measured C-01 result.
- No ETA entry/exit angular event trace is accepted.

## 3. Source acquisition register

| Source | What it supports | What it does not support |
|---|---|---|
| Omega TG-19-C-001-FDE, Calibre 2500A, 6 July 2004, printed page 7 | Co-Axial assembly description; C solidary with D; assembly context | Complete measured event trace; C/D fixed phase angle; C leaf count |
| Omega TG-19-C-001-FDE, printed pages 8–9 | Eight-repeat wheel lubrication procedure; separate pinion lubrication procedure | Advancement count per balance cycle; total pinion leaf count |
| Omega 2500A spare-parts pages | Part identities including intermediate escape wheel 30.039 and Co-Axial wheel 30.040 | Complete functional-letter-to-part-number crosswalk without an explicit drawing callout |
| ETA CT 2824-2 FDE 481688 20, 12 June 2015 | Component position 9 and article 7613226056473; component identity and assembly context | Escape-wheel tooth count from the small illustration |
| ETA official 2824-2 product page | Calibre-level specifications and official product identity | Escape-wheel tooth count or event-angle trace |
| Secondary ETA technical references | Lead for a possible 20-tooth hypothesis | Manufacturer-confirmed count; acceptance as a model input |

Source URLs:
- Omega guide: https://myretrowatches.co.uk/wp-content/uploads/2024/01/Omega-calibre-2500A.pdf
- ETA technical communication: https://myretrowatches.co.uk/wp-content/uploads/2023/03/ETA-2824-2.pdf
- ETA official calibre page: https://portal.eta.ch/en/mecaline/2824-2-2824-2-5.html
- Secondary 20-tooth lead (not authoritative): https://opentimegrapher.org/calibres/eta/2824-2/

## 4. Acquisition workflow

1. **Identify the target before imaging.** Record calibre, exact part number, variant/revision, manufacturer designation, and whether the item is a complete movement, loose component, donor component or drawing.
2. **Establish provenance.** Record supplier/source, acquisition date, packaging/label references, chain of custody and any uncertainty about authenticity or variant. A seller description alone is not proof of identity.
3. **Capture the untouched source.** Preserve original PDF pages or camera files. Record file name, file size, capture date, device/lens or scanner, and SHA-256 hash. Never overwrite the original with a crop, sharpened, perspective-corrected or annotated derivative.
4. **Capture calibrated views.** Obtain a perpendicular plan view for tooth/leaf geometry, plus side/elevation views where height, overlap or axial relationship matters. Include a calibrated scale or certified reticle in the same plane as the measured feature.
5. **Check image suitability.** Reject images with unresolved teeth/leaves, clipping, glare, motion blur, compression artefacts, unknown scale, perspective distortion, hidden contact features or an ambiguous part identity.
6. **Register geometry.** Record image orientation, view type, datum definition, center estimate, axis estimate, scale calibration, distortion correction method and all crop coordinates. Retain raw and processed images separately.
7. **Measure independently.** A first reviewer records the count and angular feature positions. A second reviewer independently repeats the count from the raw/calibrated source without seeing the first result.
8. **Reconcile.** If reviewers disagree, the feature is obscured, or uncertainty exceeds the predeclared tolerance, mark the field unresolved and obtain better evidence. Do not average conflicting tooth counts.
9. **Promote only accepted observations.** An accepted count or angle becomes a source-backed measurement only after identity, image quality, calibration, repeatability and review gates pass.
10. **Link to the existing ledger.** Map accepted observations to WP-SMEP-003 event/contact-pair records. Do not create a parallel event schema, validator or kinematic solver.

## 5. Image and drawing acceptance standard

A source image is eligible for quantitative extraction only when all applicable conditions pass:

- **Identity:** exact part/calibre association is traceable.
- **View:** the feature is shown in a known plan/elevation/section view. An exploded or perspective illustration may support identity and assembly context, but not quantitative angular metrology unless independently calibrated for that plane.
- **Resolution:** every tooth/leaf boundary and relevant contact feature is separately resolved with visible margins; no count depends on guessing a partially hidden feature.
- **Scale:** calibration is in the same plane as the feature. Page size, screen pixels, nominal movement diameter or an unrelated dimension is not an acceptable substitute.
- **Distortion:** perspective, lens and scanner distortion are either negligible within the stated uncertainty or characterized and corrected with a documented method.
- **Datum:** center/axis and angular zero are explicitly defined and reproducible.
- **Integrity:** original file and cryptographic hash are retained; processing steps are reproducible.
- **Repeatability:** independent count/measurement agrees within the declared uncertainty.
- **Review:** reviewer identity, date, disposition and rationale are recorded.

No universal pixel threshold is substituted for these conditions. Resolution is adequate only if the smallest relevant feature is unambiguously resolved at the required measurement uncertainty.

## 6. Controlled inspection record

Each inspection record must contain:

| Field | Requirement |
|---|---|
| Record ID | Unique immutable identifier |
| Reference track | `omega_2500a_coaxial` or `eta_2824_2_swiss_lever` |
| Calibre / variant | Exact designation and known revision |
| Part identity | Manufacturer part number and designation; unknown values remain null |
| Provenance | Supplier/source, acquisition date, chain-of-custody notes |
| Source asset | Original file name, media type, file size and SHA-256 |
| Capture | Date, device/scanner, lens/magnification, orientation |
| View | Plan, elevation, section, assembly or exploded; identify projection |
| Calibration | Scale artifact, certified value, plane, calibration uncertainty |
| Datum | Center/axis method, angular zero and orientation convention |
| Observation | Tooth/leaf count, feature coordinates or angular positions; only when measurable |
| Uncertainty | Method, estimate, units and confidence/coverage convention |
| Processing | Crop coordinates and every transformation applied |
| Review | Independent reviewer, date, result and comments |
| Disposition | `accepted`, `provisional`, `rejected` or `unresolved` |
| Evidence links | Source page/figure and related WP-SMEP-003 record IDs |

### 6.1 Starter record template

```yaml
record_id: "C01-REF-INSPECT-0001"
reference_track: null
calibre: null
variant_revision: null
part_number: null
part_designation: null
provenance:
  source: null
  acquired_on: null
  chain_of_custody: null
source_asset:
  original_filename: null
  media_type: null
  byte_size: null
  sha256: null
capture:
  captured_on: null
  device_or_scanner: null
  lens_or_magnification: null
  view: null
  projection: null
calibration:
  artifact: null
  scale_value: null
  units: null
  same_plane_confirmed: false
  uncertainty: null
datum:
  center_method: null
  angular_zero: null
  positive_direction: null
observations:
  tooth_or_leaf_count: null
  angular_positions: []
  contact_features: []
uncertainty_method: null
processing_steps: []
independent_review:
  reviewer: null
  reviewed_on: null
  disposition: unresolved
  rationale: null
evidence_links: []
```

Null means unknown, not zero. A provisional observation must not be consumed as an accepted kinematic input.

## 7. Promotion gates

| Gate | Minimum evidence | Permitted use |
|---|---|---|
| G0 — identified | Traceable calibre and part identity | Inventory and source tracking only |
| G1 — image accepted | Raw asset, provenance, view, resolution and calibration pass | Qualitative inspection and reproducible measurement preparation |
| G2 — geometry observed | Independently reviewed count/feature locations with uncertainty | Component-level geometric evidence only |
| G3 — event evidence accepted | Complete event/contact identity, angular before/after evidence and cycle context | Candidate WP-SMEP-003 event records |
| G4 — kinematic closure review | Complete selected architecture, event ledger, wheel topology and independent calculation review | Conditional WP-81/WP-25 rate calculation; still not design approval |

A G2 tooth count does not establish events per beat, events per complete balance cycle, teeth advanced per event or RPM. G3 must explicitly identify whether an event advances a wheel. Only WP-SMEP-003's explicit `wheel_advancement` record may carry unwrapped wheel-angle before/after values. WP-81 and WP-25 remain the calculation authorities.

## 8. Omega-specific rigid-body control

For the functional Omega 2500A double Co-Axial wheel B:

- Represent C and D as features/wheel systems on one rigid body.
- Use one body angle `theta_B(t)` and one angular velocity `omega_B(t)`.
- Record a fixed C-to-D phase relationship only after measured or manufacturer-dimensioned evidence establishes it.
- Preserve separate C-side and D-side contact/event identifiers.
- Do not sum their separate contact paths as though they were two independent rotations.
- Do not infer a C tooth/leaf count from D's eight-tooth lubrication instruction or from the separate intermediate escape wheel 30.039.

## 9. ETA-specific open evidence

The ETA 2824-2 article 7613226056473 remains the manufacturer-identified escape-wheel part. The 20-tooth value remains a secondary hypothesis until one of the following is obtained:

1. a manufacturer-issued drawing/specification explicitly stating the count; or
2. a traceable, identity-confirmed physical part inspected under G1/G2 with independently repeated count and uncertainty.

Even after the count is accepted, a complete entry/exit event map and measured angular advancement evidence are still required before event-rate closure.

## 10. Exit criteria and next action

WP-88 is complete as a documentary acquisition protocol when its record fields, acceptance rules and promotion gates are present. The next evidence-dependent action is to obtain either:
- a high-resolution manufacturer drawing with a traceable part cross-reference and calibrated dimensions; or
- an identity-confirmed physical reference component and calibrated inspection images.

Until then, the following remain **open**: Omega C/D fixed phase angle, C leaf count, complete Omega event trace, ETA escape-wheel tooth count, ETA event trace, event count per balance cycle, angular advancement per event and wheel-speed closure.

No escapement is selected. No C-01 geometry is released. No procurement, fabrication, assembly, merge or deployment is authorized.
