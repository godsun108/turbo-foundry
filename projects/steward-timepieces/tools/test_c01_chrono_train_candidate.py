import unittest
from c01_chrono_train_candidate import evaluate_candidate


def fixture():
    return {
        "candidate_id": "C01-CHRONO-TRAIN-CANDIDATE-001",
        "status": "illustrative_kinematic_candidate",
        "source": {
            "arbor_id": "C01-CHRONO-SOURCE-ARBOR",
            "rpm": "1",
            "assumption_id": "ASSUMPTION-SOURCE-1RPM",
            "source_revision": "WP69-0.1"
        },
        "gears": [
            {"gear_id": "G-SEC-10", "arbor_id": "C01-CHRONO-SECONDS-ARBOR", "teeth": 10},
            {"gear_id": "G-MIN-60A", "arbor_id": "C01-MINUTE-INTERMEDIATE-ARBOR", "teeth": 60},
            {"gear_id": "G-MIN-12", "arbor_id": "C01-MINUTE-INTERMEDIATE-ARBOR", "teeth": 12},
            {"gear_id": "G-MIN-60B", "arbor_id": "C01-MINUTE-REGISTER-ARBOR", "teeth": 60},
            {"gear_id": "G-HR-10A", "arbor_id": "C01-MINUTE-REGISTER-ARBOR", "teeth": 10},
            {"gear_id": "G-HR-40", "arbor_id": "C01-HOUR-INTERMEDIATE-ARBOR", "teeth": 40},
            {"gear_id": "G-HR-10B", "arbor_id": "C01-HOUR-INTERMEDIATE-ARBOR", "teeth": 10},
            {"gear_id": "G-HR-60", "arbor_id": "C01-HOUR-REGISTER-ARBOR", "teeth": 60}
        ],
        "branches": [
            {
                "branch_id": "CENTRAL-CHRONO-SECONDS",
                "input_arbor_id": "C01-CHRONO-SOURCE-ARBOR",
                "output_arbor_id": "C01-CHRONO-SECONDS-ARBOR",
                "target_period_seconds": "60",
                "stages": [{"stage_type": "direct_coupling", "input_arbor_id": "C01-CHRONO-SOURCE-ARBOR", "output_arbor_id": "C01-CHRONO-SECONDS-ARBOR", "ratio": "1", "evidence_id": "ASSUMPTION-DIRECT-1-TO-1", "source_revision": "WP69-0.1"}]
            },
            {
                "branch_id": "ELAPSED-MINUTES-30",
                "input_arbor_id": "C01-CHRONO-SECONDS-ARBOR",
                "output_arbor_id": "C01-MINUTE-REGISTER-ARBOR",
                "target_period_seconds": "1800",
                "stages": [
                    {"driver_gear_id": "G-SEC-10", "driven_gear_id": "G-MIN-60A", "mesh_type": "external"},
                    {"driver_gear_id": "G-MIN-12", "driven_gear_id": "G-MIN-60B", "mesh_type": "external"}
                ]
            },
            {
                "branch_id": "ELAPSED-HOURS-12",
                "input_arbor_id": "C01-MINUTE-REGISTER-ARBOR",
                "output_arbor_id": "C01-HOUR-REGISTER-ARBOR",
                "target_period_seconds": "43200",
                "stages": [
                    {"driver_gear_id": "G-HR-10A", "driven_gear_id": "G-HR-40", "mesh_type": "external"},
                    {"driver_gear_id": "G-HR-10B", "driven_gear_id": "G-HR-60", "mesh_type": "external"}
                ]
            }
        ]
    }


class ChronographTrainCandidateTests(unittest.TestCase):
    def test_exact_branch_closure(self):
        result = evaluate_candidate(fixture())
        self.assertTrue(result["all_ratios_close_exactly"])
        self.assertEqual(result["branches"]["CENTRAL-CHRONO-SECONDS"]["output_rpm"], "1")
        self.assertEqual(result["branches"]["ELAPSED-MINUTES-30"]["output_rpm"], "1/30")
        self.assertEqual(result["branches"]["ELAPSED-HOURS-12"]["output_rpm"], "1/720")

    def test_minute_and_hour_directions(self):
        result = evaluate_candidate(fixture())
        self.assertEqual(result["branches"]["ELAPSED-MINUTES-30"]["direction"], "same")
        self.assertEqual(result["branches"]["ELAPSED-HOURS-12"]["direction"], "same")

    def test_source_is_explicitly_only_an_assumption(self):
        result = evaluate_candidate(fixture())
        self.assertEqual(result["source_rpm_assumption"], "1")
        self.assertFalse(result["physical_fit_verified"])

    def test_duplicate_gear_id_rejected(self):
        data = fixture()
        data["gears"].append(dict(data["gears"][0]))
        with self.assertRaises(ValueError):
            evaluate_candidate(data)

    def test_disconnected_path_rejected(self):
        data = fixture()
        data["branches"][1]["stages"][1]["driver_gear_id"] = "G-HR-10A"
        with self.assertRaises(ValueError):
            evaluate_candidate(data)

    def test_wrong_target_does_not_pass(self):
        data = fixture()
        data["branches"][1]["target_period_seconds"] = "1200"
        result = evaluate_candidate(data)
        self.assertFalse(result["branches"]["ELAPSED-MINUTES-30"]["exact_kinematic_closure"])


if __name__ == "__main__":
    unittest.main()
