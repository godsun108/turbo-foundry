import unittest
from c01_escapement_kinematics import EscapementModelError, build_event_schedule


def valid(**overrides):
    data = {
        "architecture": "swiss_lever_reference",
        "frequency_hz": 4.0,
        "events_per_cycle": 2,
        "escape_wheel_teeth": 15,
        "teeth_advanced_per_event": 1,
        "duration_s": 1.0,
        "source_revision": "SYNTHETIC-TEST-REV",
        "evidence_id": "SYNTHETIC-FIXTURE-NOT-DESIGN-DATA",
        "event_convention": "illustrative one tooth per alternating pallet event",
    }
    data.update(overrides)
    return data


class EscapementKinematicsTests(unittest.TestCase):
    def test_4hz_reference_timing(self):
        result = build_event_schedule(valid())
        self.assertEqual(result["event_count"], 8)
        self.assertAlmostEqual(result["derived"]["full_balance_cycle_s"], 0.25)
        self.assertAlmostEqual(result["derived"]["event_interval_s"], 0.125)
        self.assertAlmostEqual(result["derived"]["event_rate_hz"], 8.0)

    def test_wheel_speed_is_conditional_on_explicit_tooth_count(self):
        result = build_event_schedule(valid(escape_wheel_teeth=16))
        self.assertAlmostEqual(result["derived"]["wheel_speed_rpm"], 30.0)
        self.assertEqual(result["inputs"]["escape_wheel_teeth"], 16)
        self.assertFalse(result["physical_validation"])

    def test_alternating_pallet_side(self):
        events = build_event_schedule(valid())["events"]
        self.assertEqual([e["pallet_side"] for e in events[:4]], ["entry", "exit", "entry", "exit"])

    def test_duration_limits_event_count(self):
        self.assertEqual(build_event_schedule(valid(duration_s=0.5))["event_count"], 4)

    def test_missing_provenance_rejected(self):
        with self.assertRaises(EscapementModelError):
            build_event_schedule(valid(evidence_id=""))

    def test_unknown_architecture_rejected(self):
        with self.assertRaises(EscapementModelError):
            build_event_schedule(valid(architecture="coaxial"))

    def test_invalid_numeric_and_counts_rejected(self):
        for change in ({"frequency_hz": 0}, {"escape_wheel_teeth": 0},
                       {"events_per_cycle": 1.5}, {"teeth_advanced_per_event": 16},
                       {"duration_s": float("nan")}):
            with self.subTest(change=change), self.assertRaises(EscapementModelError):
                build_event_schedule(valid(**change))


if __name__ == "__main__":
    unittest.main()
