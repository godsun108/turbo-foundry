# WP-96 — C-01 Barrel Measurement Data Schema and Validation

- **Document ID:** SEB-C01-WP-96
- **Revision:** 0.1
- **Status:** Software schema and synthetic validation implementation; no physical measurement campaign authorized
- **Program:** STEWARD C-01
- **Branch:** `steward/c01-wp79-calendar-drive-correction-contract-v1`
- **Predecessor:** WP-95
- **Related authorities:** WP-27, WP-28 and WP-66
- **Implementation:** `tools/c01_barrel_data_schema.py`
- **Tests:** `tools/test_c01_barrel_data_schema.py`
- **Runtime:** Python standard library only; no third-party package required

## 1. Objective

Turn the WP-95 normalized measurement record and metadata requirements into an executable, deterministic validation layer.

WP-96 provides:
1. a controlled schema version and ordered CSV header;
2. manifest validation for campaign, specimen, channel, instrument, calibration and raw-file metadata;
3. record validation for required identity, timestamps, units, numeric values, status and quality flags;
4. series-level uniqueness and time/sample ordering checks;
5. record-to-manifest consistency checks;
6. deterministic serialization and SHA-256 text digest support; and
7. synthetic regression tests for valid and invalid inputs.

The implementation validates data structure and traceability metadata. It does not certify an instrument, verify a calibration certificate, prove a file digest against an external file unless the caller supplies and compares the actual bytes, establish measurement truth, approve an operating limit, or authorize hardware testing.

## 2. Authority and scope

- WP-95 remains the acquisition-plan and field-definition authority.
- WP-27 remains the torque-angle integration and barrel-energy calculation authority.
- WP-28 remains the torque/speed-to-escapement matching and reserve-state authority.
- WP-66 remains the physical instrumented test-system architecture authority.
- WP-96 validates the normalized evidence envelope and its internal consistency.

WP-96 does not duplicate WP-27's energy calculation, WP-28's power matching or WP-66's instrument channel acceptance. It ensures that a downstream calculation can be traced to a declared campaign, specimen, trial, channel, boundary, status and source digest.

## 3. Controlled schema

Schema identifier:

`steward.c01.barrel-measurement.v1`

The normalized long-form CSV uses this exact field order:

| Field | Required | Meaning |
|---|---:|---|
| campaign_id | Yes | Measurement campaign identity |
| specimen_id | Yes | Physical specimen identity |
| trial_id | Yes | Repeat/test identity |
| channel_id | Yes | Instrument channel identity |
| timestamp_utc | Yes | ISO-8601 timestamp with explicit offset |
| sample_index | Yes | Non-negative integer within a channel/trial series |
| angle_rad | Field may be blank | Measured angular position |
| torque_nm | Field may be blank | Measured torque |
| speed_rad_s | Field may be blank | Measured angular speed |
| temperature_c | Field may be blank | Measured temperature |
| direction | Yes | Controlled direction/state token |
| state_id | Yes | Declared operating state |
| boundary_id | Yes | Physical measurement plane |
| value_status | Yes | MEASURED, SUPPLIER, ASSUMED or CALCULATED |
| quality_flag | Yes | VALID, CLIPPED, MISSING, SUSPECT or EXCLUDED |
| source_file_sha256 | Yes | 64-character hexadecimal source-file digest |

Blank numeric values represent unavailable/not-applicable measurements; they are not zero. A valid row must contain at least one numeric measurement. Units are controlled by the channel manifest, not guessed from the CSV value.

Allowed direction values:
- `LOADING`
- `UNLOADING`
- `FORWARD`
- `REVERSE`
- `STATIONARY`
- `NOT_APPLICABLE`

The implementation requires finite numeric values. NaN and infinity are rejected. Negative values are retained where physically meaningful; WP-96 does not silently clamp measured signs.

## 4. Manifest contract

A companion manifest must declare:
- schema version;
- campaign and specimen IDs;
- movement, fixture and procedure revisions;
- operator and manifest creation timestamp;
- timebase and measurement boundary;
- sign convention and processing version;
- a unique channel register with measurand, unit, instrument ID, calibration record/status, evidence ID and source revision; and
- raw-file names and SHA-256 digests.

The validator checks manifest structure, required identifiers, timestamp syntax, unique channel IDs and digest shape. It does not open instrument files or certify that a digest corresponds to the bytes named in the manifest. A future ingestion layer must compute the digest from the actual immutable raw bytes and compare it with the manifest before accepting the artifact.

Calibration states are preserved as `current`, `expired`, `unknown` or `not_applicable`. A record classified as MEASURED is rejected against a channel whose calibration status is not current. Expired or unknown calibration metadata may still be retained for historical or rejected evidence; it cannot be silently promoted to valid measured data.

## 5. Validation behavior

### 5.1 Record-level checks

The validator checks:
- all controlled fields are present;
- non-empty identity and provenance fields;
- ISO-8601 timestamps with an explicit offset;
- non-negative integer sample index;
- finite numeric values or blank numeric cells;
- controlled direction, status and quality values;
- 64-character hexadecimal source digest;
- at least one numeric value for a VALID row;
- campaign/specimen/channel/boundary consistency with the manifest; and
- applicable channel units and current calibration for MEASURED records.

### 5.2 Series-level checks

Within each campaign/trial/channel series:
- sample identity must be unique;
- timestamps must strictly increase;
- sample indices must strictly increase.

The validator does not reorder rows, interpolate missing samples, filter noise, remove outliers, convert supplier values into measured values, or infer a torque curve from sparse points.

### 5.3 CSV checks

CSV parsing requires the exact WP-95 header and field order. Parsing produces a validation summary only; the original native instrument export must remain immutable and be retained separately.

### 5.4 Provenance and hashing

The module provides SHA-256 over UTF-8 text and stable canonical JSON serialization for reproducible metadata/report comparisons. The digest helper is not a substitute for hashing the actual original binary/native file. The native file's byte-level digest must be computed by the ingestion process before normalization.

## 6. Software interface

The module exposes:
- `validate_manifest(manifest)`
- `validate_record(row, manifest=...)`
- `validate_records(rows, manifest=...)`
- `parse_csv(text, manifest=...)`
- `sha256_text(content)`
- `canonical_json(value)`

Validation raises `SchemaError` (a `ValueError` subclass) for invalid inputs. Successful summaries report schema identity and counts. They do not return a physical acceptance certificate.

No external dependency, network access, hardware driver or instrument control is used.

## 7. Synthetic regression test coverage

The regression suite covers:
- manifest structure and preservation of calibration status;
- valid record parsing and blank optional measurement cells;
- rejection of MEASURED data with expired calibration;
- rejection of channel/unit mismatch;
- rejection of timestamps without an explicit offset;
- rejection of non-finite numeric values;
- duplicate sample identity rejection;
- non-monotonic timestamp/sample-index rejection;
- exact CSV header and order;
- deterministic SHA-256 and canonical JSON behavior; and
- empty dataset rejection.

All fixtures are synthetic software test values. They are not torque, speed, spring, barrel, instrument or reserve measurements for C-01.

Run from the tools directory:

```sh
python -m unittest test_c01_barrel_data_schema.py
```

Run the related energy and instrument-system regression suites separately:

```sh
python -m unittest test_c01_barrel_power.py
python -m unittest test_c01_source_train_test_system.py
```

## 8. Known integration issue — WP-66 campaign validator

The current WP-66 software validator's `validate_campaign` requires `candidate_architecture` to be either `column_wheel` or `cam_lever`. This is a chronograph-control architecture field, not a necessary property of a barrel torque-angle measurement campaign. It can couple source-system measurement readiness to an unrelated chronograph architecture decision.

WP-96 does not silently modify WP-66. Track a separate WP-66 correction to:
- separate the barrel/going-train campaign identity from chronograph-control architecture;
- make chronograph architecture optional unless the specific campaign tests chronograph loading;
- retain explicit architecture validation when a chronograph-on/off comparison requires it; and
- add regression tests proving a barrel-only measurement campaign does not require a chronograph architecture selection.

No architecture is selected by this finding.

## 9. Limitations and next interfaces

WP-96 currently validates the WP-95 CSV/manifest contract but does not yet:
- ingest and hash actual binary instrument exports;
- verify calibration certificates or traceability chains;
- calculate a complete uncertainty budget;
- reconcile all raw channel units against a signed instrument register;
- execute WP-27 torque-angle integration directly from accepted CSV records;
- match WP-28 reserve-state records to a physical movement;
- verify WP-66 fixture parasitic loads or sampling bandwidth; or
- authorize specimen handling or testing.

The next software increment should be a controlled ingestion adapter that validates the manifest, hashes actual raw bytes, parses normalized CSV, preserves source-file linkage, and passes only accepted MEASURED torque-angle branches into WP-27 with specimen, trial, branch, endpoint and uncertainty references intact.

## 10. Release gates and non-authorizations

WP-96 is ready for code review when the schema and synthetic tests pass in the repository's supported Python environment and the PR CI reports the result.

It does not authorize:
- acquisition or handling of a mainspring/barrel specimen;
- spring winding, unwinding, opening or disassembly;
- instrument or fixture procurement;
- supplier contact;
- physical measurements or powered testing;
- selection of spring/barrel geometry, torque limits or operating endpoints;
- design freeze, manufacturing CAD release, fabrication or assembly;
- PR merge or deployment.

**Disposition:** WP-96 establishes the first executable data-integrity layer for the C-01 barrel measurement pipeline. Physical engineering conclusions remain blocked until real, traceable, independently reviewed measurements exist.
