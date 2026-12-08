"""Synthetic WP-96 schema tests; fixtures are not physical C-01 measurements."""
import unittest
from c01_barrel_data_schema import (
    CSV_FIELDS, SCHEMA_VERSION, SchemaError, canonical_json, parse_csv,
    sha256_text, validate_manifest, validate_record, validate_records,
)

DIGEST = "a" * 64

def manifest():
    return {
        "schema_version": SCHEMA_VERSION,
        "campaign_id": "SYN-CAMPAIGN",
        "specimen_id": "SYN-SPECIMEN",
        "movement_revision": "synthetic-movement-r1",
        "fixture_revision": "synthetic-fixture-r1",
        "procedure_revision": "synthetic-procedure-r1",
        "operator": "synthetic-test",
        "created_utc": "2026-12-08T12:00:00Z",
        "timebase_id": "synthetic-clock",
        "boundary_id": "barrel-arbor-plane",
        "sign_convention": "synthetic-positive",
        "processing_version": "test-only",
        "channels": [{
            "channel_id": "torque-01", "measurand": "torque",
            "field": "torque_nm", "unit": "N·m", "instrument_id": "synthetic-instrument",
            "calibration_record_id": "synthetic-cal", "calibration_status": "current",
            "evidence_id": "synthetic-evidence", "source_revision": "synthetic-r1"
        }],
        "raw_files": [{"file_name": "synthetic-native.csv", "sha256": DIGEST}],
    }

def record(**overrides):
    row = {
        "campaign_id": "SYN-CAMPAIGN", "specimen_id": "SYN-SPECIMEN",
        "trial_id": "trial-01", "channel_id": "torque-01",
        "timestamp_utc": "2026-12-08T12:00:00Z", "sample_index": "0",
        "angle_rad": "0.0", "torque_nm": "0.001", "speed_rad_s": "",
        "temperature_c": "22.0", "direction": "UNLOADING",
        "state_id": "state-01", "boundary_id": "barrel-arbor-plane",
        "value_status": "MEASURED", "quality_flag": "VALID",
        "source_file_sha256": DIGEST,
    }
    row.update(overrides)
    return row

class WP96SchemaTests(unittest.TestCase):
    def test_manifest_validates(self):
        result = validate_manifest(manifest())
        self.assertTrue(result["manifest_valid"])
        self.assertFalse(result["hardware_test_authorized"])

    def test_manifest_preserves_expired_calibration_for_record_level_rejection(self):
        bad = manifest()
        bad["channels"][0]["calibration_status"] = "expired"
        self.assertEqual(validate_manifest(bad)["manifest_valid"], True)

    def test_record_validates_against_manifest(self):
        result = validate_record(record(), manifest=manifest())
        self.assertEqual(result["torque_nm"], 0.001)
        self.assertIsNone(result["speed_rad_s"])

    def test_measured_record_rejects_expired_calibration(self):
        m = manifest()
        m["channels"][0]["calibration_status"] = "expired"
        with self.assertRaises(SchemaError):
            validate_record(record(), manifest=m)

    def test_wrong_units_rejected(self):
        m = manifest()
        m["channels"][0]["unit"] = "N"
        with self.assertRaises(SchemaError):
            validate_record(record(), manifest=m)

    def test_timestamp_requires_timezone(self):
        with self.assertRaises(SchemaError):
            validate_record(record(timestamp_utc="2026-12-08T12:00:00"))

    def test_timestamp_requires_utc_normalization(self):
        with self.assertRaises(SchemaError):
            validate_record(record(timestamp_utc="2026-12-08T07:00:00-05:00"))

    def test_duplicate_raw_file_names_rejected(self):
        m = manifest()
        m["raw_files"].append(dict(m["raw_files"][0]))
        with self.assertRaises(SchemaError):
            validate_manifest(m)

    def test_nan_rejected(self):
        with self.assertRaises(SchemaError):
            validate_record(record(torque_nm="NaN"))

    def test_duplicate_sample_identity_rejected(self):
        with self.assertRaises(SchemaError):
            validate_records([record(), record()])

    def test_series_order_rejected(self):
        first = record()
        second = record(timestamp_utc="2026-12-08T12:00:01Z", sample_index="1")
        third = record(timestamp_utc="2026-12-08T12:00:00.500Z", sample_index="2")
        with self.assertRaises(SchemaError):
            validate_records([first, second, third])

    def test_csv_header_order_is_controlled(self):
        header = ",".join(CSV_FIELDS)
        row = ",".join([
            "SYN-CAMPAIGN", "SYN-SPECIMEN", "trial-01", "torque-01",
            "2026-12-08T12:00:00Z", "0", "0.0", "0.001", "",
            "22.0", "UNLOADING", "state-01", "barrel-arbor-plane",
            "MEASURED", "VALID", DIGEST
        ])
        result = parse_csv(header + "\n" + row, manifest=manifest())
        self.assertEqual(result["record_count"], 1)

    def test_source_digest_helper(self):
        self.assertEqual(sha256_text("abc"), "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")

    def test_canonical_json_stable(self):
        self.assertEqual(canonical_json({"b": 1, "a": 2}), '{"a":2,"b":1}')

    def test_empty_dataset_rejected(self):
        with self.assertRaises(SchemaError):
            validate_records([])

if __name__ == "__main__":
    unittest.main()
