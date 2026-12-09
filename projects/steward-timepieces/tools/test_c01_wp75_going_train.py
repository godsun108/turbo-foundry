"""Regression tests for the WP-75 P0 going-train graph."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

from c01_wp75_going_train import GoingTrainError, validate_graph


DATA = Path(__file__).resolve().parents[1] / "data" / "c01-wp75-p0-going-train-graph.json"


class TestWP75GoingTrain(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = json.loads(DATA.read_text(encoding="utf-8"))

    def test_initial_functional_graph_is_structurally_valid(self):
        self.assertIn("schema_valid", validate_graph(self.baseline))

    def test_p1_calendar_branch_is_weekday_date_only(self):
        node = next(node for node in self.baseline["nodes"] if node["id"] == "P1-CALENDAR")
        self.assertEqual(node["role"], "weekday_date_calendar_branch")
        self.assertNotIn("month", node["role"].lower())

    def test_duplicate_node_id_is_rejected(self):
        data = deepcopy(self.baseline)
        data["nodes"].append(deepcopy(data["nodes"][0]))
        with self.assertRaisesRegex(GoingTrainError, "unique"):
            validate_graph(data)

    def test_unknown_edge_endpoint_is_rejected(self):
        data = deepcopy(self.baseline)
        data["edges"][0]["to"] = "P0-NOT-DEFINED"
        with self.assertRaisesRegex(GoingTrainError, "unknown node"):
            validate_graph(data)

    def test_open_edge_cannot_claim_ratio_or_geometry(self):
        data = deepcopy(self.baseline)
        data["edges"][0]["ratio"] = {"numerator": 1, "denominator": 6}
        with self.assertRaisesRegex(GoingTrainError, "cannot contain"):
            validate_graph(data)

    def test_ratio_candidate_requires_explicit_integer_tooth_counts(self):
        data = deepcopy(self.baseline)
        edge = data["edges"][0]
        edge["status"] = "ratio_candidate"
        edge["ratio"] = {"numerator": 1, "denominator": 6}
        edge["tooth_counts"] = [10]
        with self.assertRaisesRegex(GoingTrainError, "requires"):
            validate_graph(data)

    def test_ratio_must_match_driver_and_driven_teeth(self):
        data = deepcopy(self.baseline)
        edge = data["edges"][0]
        edge["status"] = "ratio_candidate"
        edge["ratio"] = {"numerator": 1, "denominator": 5}
        edge["tooth_counts"] = [10, 60]
        with self.assertRaisesRegex(GoingTrainError, "does not match"):
            validate_graph(data)

    def test_release_claim_is_rejected(self):
        data = deepcopy(self.baseline)
        data["release_flags"]["manufacturing_release"] = True
        with self.assertRaisesRegex(GoingTrainError, "must remain false"):
            validate_graph(data)

    def test_oscillator_target_cannot_be_relabelled_as_measured(self):
        data = deepcopy(self.baseline)
        data["oscillator_target"]["status"] = "measured"
        with self.assertRaisesRegex(GoingTrainError, "not be represented as measured"):
            validate_graph(data)


if __name__ == "__main__":
    unittest.main()
