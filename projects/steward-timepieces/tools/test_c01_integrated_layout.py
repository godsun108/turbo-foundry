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
        self.assertIn("month_indexing", ids)
        self.assertIn("month_display", ids)
        self.assertIn("month_corrector", ids)
        self.assertIn("automatic_rotor", ids)
        self.assertTrue(all(item["xy_mm"] is None for item in baseline["components"]))

    def test_month_display_inventory_and_interfaces_are_explicit(self):
        baseline = build_baseline()
        inventory = {item["id"]: item for item in baseline["display_inventory"]}
        self.assertEqual(set(inventory), {f"DISP-{i:02d}" for i in range(1, 9)})
        self.assertEqual(inventory["DISP-08"]["component"], "month_display")
        self.assertEqual(inventory["DISP-08"]["priority"], "must")
        edges = {(edge["from"], edge["to"], edge["type"])
                 for edge in baseline["interfaces"]}
        self.assertIn(("calendar_drive", "month_indexing", "candidate_event"), edges)
        self.assertIn(("month_indexing", "month_display", "indication"), edges)
        self.assertIn(("case_interface", "month_corrector", "control"), edges)
        self.assertIn(("month_corrector", "month_indexing", "correction"), edges)
        self.assertEqual(set(baseline["common_envelope_display_candidates"]), {"D", "E", "F"})
        self.assertTrue(all(item["status"] == "candidate_not_selected"
                            for item in baseline["common_envelope_display_candidates"].values()))
        required_zone_roles = {"hour_minute_hands", "chrono_seconds", "chrono_30m",
                               "chrono_12h", "running_seconds", "weekday_display",
                               "date_display", "month_display"}
        for zones in baseline["common_envelope_display_zones"].values():
            self.assertTrue(required_zone_roles.issubset(zones))
            self.assertEqual(zones["status"], "normalized_concept_only")
        self.assertEqual(baseline["common_envelope_display_zones"]["E"]["month_display"],
                         "upper_calendar_band")
        calendars = baseline["calendar_architecture_candidates"]
        self.assertEqual(calendars["A"]["role"], "reference")
        self.assertEqual(calendars["B"]["role"], "development_challenger")
        self.assertEqual(calendars["C"]["role"], "bounded_feasibility")
        self.assertTrue(all(item["status"] == "candidate_not_selected"
                            for item in calendars.values()))
        components = {item["id"]: item for item in baseline["components"]}
        for ident in ("month_indexing", "month_display", "month_corrector"):
            self.assertIsNone(components[ident]["xy_mm"])
            self.assertIsNone(components[ident]["z_interval_mm"])


    def test_six_common_envelope_combinations_are_evidence_gated(self):
        baseline = build_baseline()
        matrix = baseline["common_envelope_comparison"]
        combinations = matrix["combinations"]
        expected = {f"{display}-{calendar}"
                    for display in ("D", "E", "F")
                    for calendar in ("A", "B")}
        self.assertEqual(matrix["combination_count"], 6)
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
