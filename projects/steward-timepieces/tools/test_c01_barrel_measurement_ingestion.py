"""Synthetic-only WP-97 ingestion tests; no fixture is physical C-01 data."""
import csv
import hashlib
import io
import unittest

from c01_barrel_data_schema import CSV_FIELDS, SCHEMA_VERSION
from c01_barrel_measurement_ingestion import IngestionError, ingest_torque_angle_csv


def fixture():
    angle_id, torque_id = "angle-01", "torque-01"
    native = b"synthetic immutable native instrument bytes"
    native_digest = hashlib.sha256(native).hexdigest()
    rows = []
    for index, angle, torque in [(0, 0.0, 0.10), (1, 1.0, 0.15), (2, 2.0, 0.10)]:
        common = {
            "campaign_id": "SYN-CAMPAIGN", "specimen_id": "SYN-SPECIMEN",
            "trial_id": "trial-01", "timestamp_utc": f"2026-12-08T12:00:0{index}Z",
            "sample_index": str(index), "speed_rad_s": "", "temperature_c": "22.0",
            "direction": "LOADING", "state_id": "state-01",
            "boundary_id": "barrel-arbor-plane", "value_status": "MEASURED",
            "quality_flag": "VALID", "source_file_sha256": native_digest,
        }
        rows.append(dict(common, channel_id=angle_id, angle_rad=str(angle), torque_nm=""))
        rows.append(dict(common, channel_id=torque_id, angle_rad="", torque_nm=str(torque)))
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=CSV_FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    normalized = output.getvalue().encode("utf-8")
    manifest = {
        "schema_version": SCHEMA_VERSION,
        "campaign_id": "SYN-CAMPAIGN", "specimen_id": "SYN-SPECIMEN",
        "movement_revision": "synthetic-movement-r1",
        "fixture_revision": "synthetic-fixture-r1",
        "procedure_revision": "synthetic-procedure-r1",
        "operator": "synthetic-test", "created_utc": "2026-12-08T12:00:00Z",
        "timebase_id": "synthetic-clock", "boundary_id": "barrel-arbor-plane",
        "sign_convention": "synthetic-positive", "processing_version": "test-only",
        "channels": [
            {"channel_id": angle_id, "measurand": "angle", "field": "angle_rad",
             "unit": "rad", "instrument_id": "synthetic-angle-instrument",
             "calibration_record_id": "synthetic-angle-cal", "calibration_status": "current",
             "evidence_id": "synthetic-angle-evidence", "source_revision": "synthetic-r1"},
            {"channel_id": torque_id, "measurand": "torque", "field": "torque_nm",
             "unit": "N·m", "instrument_id": "synthetic-torque-instrument",
             "calibration_record_id": "synthetic-torque-cal", "calibration_status": "current",
             "evidence_id": "synthetic-torque-evidence", "source_revision": "synthetic-r1"},
        ],
        "raw_files": [{"file_name": "synthetic-native.bin", "sha256": native_digest}],
    }
    return native, normalized, manifest, angle_id, torque_id


class WP97IngestionTests(unittest.TestCase):
    def call(self, **changes):
        native, normalized, manifest, angle_id, torque_id = fixture()
        args = {
            "native_raw_bytes": native, "normalized_csv_bytes": normalized,
            "raw_file_name": "synthetic-native.bin", "manifest": manifest,
            "angle_channel_id": angle_id, "torque_channel_id": torque_id,
            "operating_windows": {
                "SYN-CAMPAIGN|SYN-SPECIMEN|trial-01|LOADING|state-01|barrel-arbor-plane": {
                    "start_angle_rad": 0.0, "end_angle_rad": 2.0,
                    "approval_reference": "synthetic-review-record",
                }
            },
            "uncertainty_reference": "synthetic-uncertainty-register",
        }
        args.update(changes)
        return ingest_torque_angle_csv(**args)

    def test_ingests_and_hands_off_to_wp27(self):
        result = self.call()
        self.assertTrue(result["raw_bytes_verified_against_manifest"])
        self.assertEqual(result["branch_count"], 1)
        branch = result["branches"][0]
        self.assertEqual(branch["direction"], "LOADING")
        self.assertAlmostEqual(branch["wp27_approved_window"]["usable_spring_energy_j"], 0.25)
        self.assertFalse(result["reserve_duration_established"])
        self.assertFalse(result["hardware_test_authorized"])

    def test_raw_digest_mismatch_rejected(self):
        with self.assertRaises(IngestionError):
            self.call(native_raw_bytes=b"changed native bytes")

    def test_missing_window_approval_reference_rejected(self):
        with self.assertRaises(IngestionError):
            self.call(operating_windows={"SYN-CAMPAIGN|SYN-SPECIMEN|trial-01|LOADING|state-01|barrel-arbor-plane": {
                "start_angle_rad": 0, "end_angle_rad": 2}})

    def test_expired_calibration_rejected_for_measured_data(self):
        _, _, manifest, _, _ = fixture()
        manifest["channels"][0]["calibration_status"] = "expired"
        with self.assertRaises(IngestionError):
            self.call(manifest=manifest)

    def test_non_measured_evidence_rejected(self):
        native, normalized, manifest, angle_id, torque_id = fixture()
        text = normalized.decode("utf-8").replace(",MEASURED,VALID,", ",SUPPLIER,VALID,")
        with self.assertRaises(IngestionError):
            self.call(normalized_csv_bytes=text.encode("utf-8"))

    def test_uncertainty_reference_required(self):
        with self.assertRaises(IngestionError):
            self.call(uncertainty_reference="")

    def test_out_of_range_window_rejected_by_wp27(self):
        with self.assertRaises(IngestionError):
            self.call(operating_windows={"SYN-CAMPAIGN|SYN-SPECIMEN|trial-01|LOADING|state-01|barrel-arbor-plane": {
                "start_angle_rad": -1, "end_angle_rad": 2,
                "approval_reference": "synthetic-review"}})

    def test_unloading_curve_is_integrated_by_ascending_angle(self):
        native, normalized, manifest, angle_id, torque_id = fixture()
        rows = list(csv.DictReader(io.StringIO(normalized.decode("utf-8"))))
        for row in rows:
            row["direction"] = "UNLOADING"
            if row["channel_id"] == angle_id:
                row["angle_rad"] = str(2.0 - float(row["angle_rad"]))
        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=CSV_FIELDS, lineterminator="\\n")
        writer.writeheader()
        writer.writerows(rows)
        unloading_csv = output.getvalue().encode("utf-8")
        result = self.call(
            normalized_csv_bytes=unloading_csv,
            operating_windows={
                "SYN-CAMPAIGN|SYN-SPECIMEN|trial-01|UNLOADING|state-01|barrel-arbor-plane": {
                    "start_angle_rad": 0.0, "end_angle_rad": 2.0,
                    "approval_reference": "synthetic-unloading-review",
                }
            },
        )
        branch = result["branches"][0]
        self.assertEqual(branch["direction"], "UNLOADING")
        self.assertAlmostEqual(branch["wp27_approved_window"]["usable_spring_energy_j"], 0.25)
        self.assertEqual(branch["integration_order"],
                         "ascending_measured_angle_for_positive_work_integral")

    def test_missing_paired_channel_rejected(self):
        native, normalized, manifest, angle_id, torque_id = fixture()
        lines = normalized.decode("utf-8").splitlines()
        with self.assertRaises(IngestionError):
            self.call(normalized_csv_bytes=("\n".join(lines[:-1]) + "\n").encode("utf-8"))


if __name__ == "__main__":
    unittest.main()
