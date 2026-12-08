import unittest

from c01_integrated_layout import (
    build_baseline, evaluate_candidate, validate_interfaces,
)


class IntegratedLayoutTests(unittest.TestCase):
    def test_baseline_has_required_functional_components(self):
        baseline = build_baseline()
        ids = {item["id"] for item in baseline["components"]}
        self.assertIn("chrono_seconds", ids)
        self.assertIn("chrono_30m", ids)
        self.assertIn("chrono_12h", ids)
        self.assertIn("weekday_display", ids)
        self.assertIn("date_display", ids)
        self.assertNotIn("month_indexing", ids)
        self.assertNotIn("month_display", ids)
        self.assertNotIn("month_corrector", ids)
        self.assertIn("automatic_rotor", ids)
        self.assertTrue(all(item["xy_mm"] is None for item in baseline["components"]))

    def test_weekday_date_inventory_and_interfaces_are_explicit(self):
        baseline = build_baseline()
        inventory = {item["id"]: item for item in baseline["display_inventory"]}
        self.assertEqual(set(inventory), {f"DISP-{i:02d}" for i in range(1, 8)})
        self.assertEqual(inventory["DISP-06"]["component"], "weekday_display")
        self.assertEqual(inventory["DISP-07"]["component"], "date_display")
        edges = {(edge["from"], edge["to"], edge["type"])
                 for edge in baseline["interfaces"]}
        self.assertIn(("calendar_drive", "weekday_display", "indication"), edges)
        self.assertIn(("calendar_drive", "date_display", "indication"), edges)
        self.assertFalse(any("month" in str(value).lower()
                             for edge in baseline["interfaces"] for value in edge.values()))
        self.assertNotIn("calendar_architecture_candidates", baseline)
        for zones in baseline["common_envelope_display_zones"].values():
            self.assertTrue({"weekday_display", "date_display"}.issubset(zones))
            self.assertNotIn("month_display", zones)
            self.assertEqual(zones["status"], "normalized_concept_only")


    def test_common_envelope_candidates_are_evidence_gated(self):
        baseline = build_baseline()
        matrix = baseline["common_envelope_comparison"]
        combinations = matrix["combinations"]
        expected = {"D", "E", "F"}
        self.assertEqual(matrix["candidate_count"], 3)
        self.assertEqual({item["id"] for item in combinations}, expected)
        self.assertEqual(matrix["criterion_count"], 10)
        self.assertEqual(matrix["scoring"],
                         "prohibited_until_controlled_geometry_and_evidence_exist")
        expected_criteria = {f"CR-{i:02d}" for i in range(1, 11)}
        for item in combinations:
            self.assertEqual(item["candidate_status"], "candidate_not_selected")
            self.assertEqual(item["evaluation_status"],
                             "not_evaluable_without_controlled_envelope")
            self.assertEqual({criterion["id"] for criterion in item["criteria"]},
                             expected_criteria)
            self.assertTrue(all(criterion["status"] == "not_evaluable"
                                and criterion["result"] is None
                                and criterion["evidence_reference"] is None
                                for criterion in item["criteria"]))
            self.assertNotIn("score", item)
            self.assertNotIn("rank", item)
            self.assertNotIn("winner", item)
            self.assertEqual(item["decision"],
                             "no ranking or selection permitted until required evidence is reviewed")

    def test_baseline_interfaces_resolve(self):
        baseline = build_baseline()
        result = validate_interfaces(baseline["components"], baseline["interfaces"])
        self.assertTrue(result["all_interface_endpoints_resolve"])

    def test_missing_geometry_is_not_evaluable(self):
        baseline = build_baseline()
        result = evaluate_candidate({
            "candidate_id": "fixture-incomplete",
            "components": baseline["components"],
            "interfaces": baseline["interfaces"],
        })
        self.assertEqual(result["geometry_status"], "not_evaluable")
        self.assertEqual(result["completeness_status"], "complete_register")
        self.assertEqual(result["geometry_input_status"], "incomplete")
        self.assertEqual(result["overall_fit_status"], "not_certified")

    def test_partial_geometry_only_evaluates_supplied_subset(self):
        baseline = build_baseline()
        components = [dict(item) for item in baseline["components"]]
        components[0].update({
            "x_mm": 0, "y_mm": 0, "envelope_radius_mm": 1,
            "z_min_mm": 0, "z_max_mm": 1, "layer": "fixture",
        })
        result = evaluate_candidate({
            "candidate_id": "fixture-partial",
            "components": components,
            "interfaces": baseline["interfaces"],
        })
        self.assertEqual(result["geometry_status"], "evaluated_subset_only")
        self.assertEqual(result["geometric_component_count"], 1)
        self.assertGreater(len(result["components_missing_geometry"]), 0)
        self.assertFalse(result["interference_detected_in_evaluated_subset"])

    def test_unknown_interface_endpoint_rejected(self):
        baseline = build_baseline()
        edges = list(baseline["interfaces"]) + [{
            "from": "not_a_component", "to": "barrel", "type": "energy"
        }]
        with self.assertRaises(ValueError):
            validate_interfaces(baseline["components"], edges)

    def test_duplicate_component_id_rejected(self):
        baseline = build_baseline()
        components = list(baseline["components"]) + [dict(baseline["components"][0])]
        with self.assertRaises(ValueError):
            validate_interfaces(components, baseline["interfaces"])

    def test_display_and_packaging_options_remain_unselected(self):
        baseline = build_baseline()
        self.assertEqual(set(baseline["display_alternatives"]), {"A", "B", "C"})
        self.assertTrue(all(v["status"] == "candidate_not_selected"
                            for v in baseline["display_alternatives"].values()))
        self.assertTrue(all(v["status"] == "candidate_not_selected"
                            for v in baseline["packaging_families"]))


if __name__ == "__main__":
    unittest.main()
