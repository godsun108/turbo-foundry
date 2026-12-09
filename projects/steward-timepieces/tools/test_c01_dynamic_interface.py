"""Synthetic-only WP-98 tests; no fixture represents C-01 hardware."""
import hashlib
import unittest
from c01_dynamic_interface import DynamicInterfaceError, evaluate_dynamic_interface

def fixture():
    native = b"synthetic native synchronized interface capture"
    digest = hashlib.sha256(native).hexdigest()
    channels = {
        "supplied_torque": {"channel_id":"st","field":"torque_nm","unit":"N·m","calibration_status":"current","calibration_record_id":"cal-st"},
        "supplied_speed": {"channel_id":"ss","field":"speed_rad_s","unit":"rad/s","calibration_status":"current","calibration_record_id":"cal-ss"},
        "required_torque": {"channel_id":"rt","field":"torque_nm","unit":"N·m","calibration_status":"current","calibration_record_id":"cal-rt"},
        "required_speed": {"channel_id":"rs","field":"speed_rad_s","unit":"rad/s","calibration_status":"current","calibration_record_id":"cal-rs"},
    }
    data = {
        "schema_version":"steward.c01.wp98.dynamic-interface.v1",
        "campaign_id":"SYN-CAMPAIGN","movement_revision":"synthetic-r1",
        "test_configuration_revision":"synthetic-fixture-r1","trial_id":"synthetic-trial-01",
        "interface_id":"synthetic-escapement-input","boundary_id":"synthetic-interface-plane",
        "timebase_id":"synthetic-shared-clock","reserve_state_id":"synthetic-mid-wind",
        "reserve_state_fraction":0.5,"raw_file_name":"synthetic-interface.bin",
        "raw_file_sha256":digest,"speed_match_tolerance_fraction":0.01,
        "speed_tolerance_approval_reference":"synthetic-approved-tolerance-record",
        "channels":channels,
        "samples":[
            {"sample_index":0,"timestamp_s":0.0,"supplied_torque_nm":0.002,"supplied_speed_rad_s":10.0,"required_torque_nm":0.001,"required_speed_rad_s":10.0},
            {"sample_index":1,"timestamp_s":1.0,"supplied_torque_nm":0.002,"supplied_speed_rad_s":10.0,"required_torque_nm":0.001,"required_speed_rad_s":10.0},
            {"sample_index":2,"timestamp_s":2.0,"supplied_torque_nm":0.001,"supplied_speed_rad_s":10.0,"required_torque_nm":0.0015,"required_speed_rad_s":10.0},
        ],
    }
    return native, data

class WP98DynamicInterfaceTests(unittest.TestCase):
    def evaluate(self, native=None, dataset=None):
        n, d = fixture()
        return evaluate_dynamic_interface(n if native is None else native,
            d if dataset is None else dataset, raw_file_name="synthetic-interface.bin")

    def test_integrates_time_resolved_supply_and_demand(self):
        r = self.evaluate()
        self.assertTrue(r["native_raw_bytes_verified"])
        self.assertEqual(r["sample_count"], 3)
        self.assertAlmostEqual(r["supplied_ideal_shaft_energy_j"], 0.035)
        self.assertAlmostEqual(r["required_ideal_shaft_energy_j"], 0.0225)
        self.assertAlmostEqual(r["ideal_shaft_energy_margin_j"], 0.0125)
        self.assertFalse(r["reserve_duration_established"])
        self.assertFalse(r["hardware_test_authorized"])

    def test_negative_instantaneous_margin_not_hidden_by_positive_integral(self):
        r = self.evaluate()
        self.assertTrue(r["energy_margin_nonnegative"])
        self.assertFalse(r["all_sample_speed_and_torque_checks_passed"])
        self.assertFalse(r["wp28_evaluation"]["passed"])

    def test_native_digest_mismatch_rejected(self):
        with self.assertRaises(DynamicInterfaceError):
            self.evaluate(native=b"different native capture")

    def test_uncalibrated_channel_rejected(self):
        _, d = fixture()
        d["channels"]["required_speed"]["calibration_status"] = "expired"
        with self.assertRaises(DynamicInterfaceError):
            self.evaluate(dataset=d)

    def test_speed_tolerance_requires_approval_reference(self):
        _, d = fixture()
        d["speed_tolerance_approval_reference"] = ""
        with self.assertRaises(DynamicInterfaceError):
            self.evaluate(dataset=d)

    def test_timebase_must_be_strictly_monotonic(self):
        _, d = fixture()
        d["samples"][2]["timestamp_s"] = 1.0
        with self.assertRaises(DynamicInterfaceError):
            self.evaluate(dataset=d)

    def test_sample_index_must_be_strictly_monotonic(self):
        _, d = fixture()
        d["samples"][2]["sample_index"] = 1
        with self.assertRaises(DynamicInterfaceError):
            self.evaluate(dataset=d)

    def test_duplicate_channel_ids_rejected(self):
        _, d = fixture()
        d["channels"]["required_speed"]["channel_id"] = "st"
        with self.assertRaises(DynamicInterfaceError):
            self.evaluate(dataset=d)

    def test_missing_boundary_or_insufficient_samples_rejected(self):
        _, d = fixture()
        d["boundary_id"] = ""
        with self.assertRaises(DynamicInterfaceError):
            self.evaluate(dataset=d)
        _, d = fixture()
        d["samples"] = d["samples"][:1]
        with self.assertRaises(DynamicInterfaceError):
            self.evaluate(dataset=d)

if __name__ == "__main__":
    unittest.main()
