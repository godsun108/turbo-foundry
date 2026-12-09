# WP-97 — C-01 Measurement Ingestion and Energy Model Integration

- **Document ID:** SEB-C01-WP-97
- **Revision:** 0.1
- **Status:** Software integration proposal implemented with synthetic regression tests; awaiting CI and review
- **Program:** STEWARD C-01
- **Branch:** steward/c01-wp79-calendar-drive-correction-contract-v1
- **Predecessors:** WP-95 and WP-96
- **Authorities:** WP-27 (energy calculations), WP-28 (interface/reserve matching), WP-66 (measurement-system architecture)
- **Implementation:** tools/c01_barrel_measurement_ingestion.py
- **Tests:** tools/test_c01_barrel_measurement_ingestion.py
- **Runtime:** Python standard library only

## 1. Objective

Connect validated WP-96 measurement evidence to existing WP-27 torque-angle and usable-energy calculations without losing specimen, trial, branch, source-file, endpoint or uncertainty references.

WP-97 is an ingestion and provenance adapter. It does not replace WP-27, establish physical measurement truth, approve spring limits, or predict a validated reserve duration.

## 2. Data path

1. Accept immutable native instrument bytes and the exact file name recorded in the WP-96 manifest.
2. Compute SHA-256 over the actual native bytes and compare it with the manifest entry.
3. Accept the normalized WP-95 CSV as a separate processing artifact and validate its records through WP-96.
4. Require two distinct, calibrated channels: angle_rad in rad and torque_nm in N·m.
5. Require paired angle and torque rows with matching campaign, specimen, trial, direction, state, boundary, sample index and timestamp.
6. Accept only rows marked MEASURED and VALID; do not promote supplier, assumed, calculated, clipped, suspect or excluded records.
7. Keep LOADING and UNLOADING branches separate.
8. Require an external operating-window approval reference and uncertainty-register reference for each branch.
9. Pass only paired torque-angle points and referenced endpoints to WP-27's existing integrate_torque_angle and evaluate_usable_barrel_window functions.
10. Return calculated results with raw-file digest, campaign/specimen/trial identity and evidence limitations attached.

The normalized CSV is a processing representation. The native instrument file remains the immutable source artifact. The source digest in each normalized row and manifest identifies the native file, not the normalized CSV itself.

## 3. Pairing and branch identity

Pair key:

campaign_id + specimen_id + trial_id + direction + state_id + boundary_id + sample_index

Angle and torque rows must have identical UTC timestamps at each pair key. A missing partner, duplicate channel row, extra channel, non-synchronized timestamp, or invalid evidence status rejects ingestion.

Branches are never concatenated across direction, state, specimen, trial or boundary. The branch window key includes all identity and interface dimensions:

campaign_id|specimen_id|trial_id|direction|state_id|boundary_id

If a campaign includes more than one specimen or boundary, each is retained as a separate result branch. A caller must provide a separately reviewed endpoint record for every branch key.

## 4. Operating endpoints and uncertainty

WP-97 does not infer the safe or usable winding/unwinding range. Each branch requires numeric start/end angles that lie within its measured curve, plus an approval_reference identifying the external review record. The adapter records this reference but cannot authenticate the reviewer, verify the approval, or establish mechanical safety.

An uncertainty_reference is mandatory and travels with each derived branch. WP-97 does not calculate uncertainty. The uncertainty budget must be separately produced from instrument calibration, resolution, repeatability, fixture effects, angular datum, sample spacing, interpolation/integration and relevant covariance.

WP-27 rejects duplicate/non-monotonic angles and endpoints outside the measured curve. No extrapolation is allowed.

## 5. WP-27 handoff

For the positive work integral, WP-97 orders the paired quasi-static points by measured angle ascending before calling WP-27. The original acquisition sequence remains traceable through the source records and sample indices. This supports an unloading acquisition whose measured angle decreases with time without reversing or fabricating the measurements. Duplicate angles remain rejected by WP-27.

The adapter calls the existing WP-27 functions:
- integrate_torque_angle for the full measured monotonic branch;
- evaluate_usable_barrel_window for the externally approved sub-window.

The output is classified as CALCULATED_FROM_VALID_MEASURED_INPUTS, not as a new measured result. The source remains the immutable raw file and validated measured records.

Loading and unloading results remain independent. Any hysteresis calculation, averaging across trials, repeatability analysis or uncertainty propagation requires a separate controlled method and is not silently performed here.

## 6. Acceptance tests

Synthetic-only tests cover:
- successful native-byte digest check and WP-96 validation;
- paired channel and timestamp matching;
- WP-27 integration handoff;
- operating-window reference requirement;
- current calibration requirement for MEASURED records;
- source digest mismatch rejection;
- out-of-curve endpoint rejection;
- evidence-status restrictions; and
- non-authorization of hardware testing and reserve claims.

No test fixture contains physical C-01 measurements.

## 7. Known limitations and follow-on work

- WP-97 does not verify calibration certificates or measurement uncertainty calculations.
- It does not prove the native file was generated by the named instrument.
- It does not authorize specimen handling or testing.
- It does not calculate loading/unloading hysteresis, combine repeats, or estimate fatigue.
- It does not map dynamic torque/speed channels to WP-28's escapement interface.
- It does not prove barrel energy sufficiency, balance amplitude, rate stability or 60–70 hour reserve.
- The WP-66 campaign architecture-field coupling remains a separately tracked correction.
- The existing WP-27 reserve estimator accepts explicit efficiency/load inputs; WP-97 does not populate unmeasured or assumed values into that estimator.

## 8. Release boundary

WP-97 may be accepted as a software integration layer after repository CI and code review. That acceptance is not a physical measurement acceptance.

No procurement, supplier contact, specimen acquisition, spring handling, opening, winding, unwinding, powered testing, design freeze, fabrication, assembly, merge or deployment is authorized by this work package.

**Disposition:** WP-97 creates a traceable software path from WP-96 normalized measured records into WP-27 energy integration. Physical C-01 energy feasibility remains unproven until approved, calibrated, uncertainty-characterized real measurements and independent engineering review exist.
