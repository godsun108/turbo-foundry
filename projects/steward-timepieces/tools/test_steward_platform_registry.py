import copy
import unittest

from steward_platform_registry import load_registry, validate_registry


class PlatformRegistryTests(unittest.TestCase):
    def setUp(self):
        self.registry = load_registry()

    def test_registry_has_two_independent_watch_families(self):
        result = validate_registry(self.registry)
        self.assertEqual(result["family_count"], 2)
        families = {row["id"]: row for row in self.registry["families"]}
        self.assertEqual(families["C-01"]["form"], "square")
        self.assertEqual(families["CIRC-CHRONO-01"]["form"], "circular")
        self.assertIsNone(families["CIRC-CHRONO-01"]["inherits_geometry_from"])
        self.assertEqual(families["CIRC-CHRONO-01"]["module_ids"], [])

    def test_modules_and_interfaces_are_unique_and_resolvable(self):
        result = validate_registry(self.registry)
        self.assertEqual(result["module_count"], 10)
        self.assertEqual(result["interface_count"], 27)
        self.assertEqual(result["released_interfaces"], 0)

    def test_no_unproven_reuse_or_compatibility_is_claimed(self):
        for module in self.registry["modules"]:
            self.assertEqual(module["reuse_class"], "unassessed")
            self.assertEqual(module["evidence_references"], [])
        for interface in self.registry["interfaces"]:
            self.assertEqual(interface["compatibility_status"], "unassessed")
            self.assertEqual(interface["verification_status"], "not_evaluable")
            self.assertEqual(interface["approval_status"], "not_approved")
            self.assertEqual(interface["physical_definition_status"], "not_defined")
        self.assertEqual(self.registry["compatibility_matrix"], [])
        self.assertEqual(self.registry["verification_evidence"], [])

    def test_candidate_and_unknown_evidence_cannot_become_a_pass(self):
        self.assertTrue(self.registry["policy"]["unknowns_are_not_passes"])
        self.assertTrue(self.registry["policy"]["candidate_is_not_selected"])
        self.assertFalse(self.registry["policy"]["physical_dimensions_inferred"])
        self.assertFalse(self.registry["policy"]["automated_release_authority"])

    def test_released_interface_without_evidence_is_rejected(self):
        invalid = copy.deepcopy(self.registry)
        invalid["interfaces"][0]["status"] = "released"
        with self.assertRaisesRegex(ValueError, "released interface"):
            validate_registry(invalid)

    def test_duplicate_interface_identifier_is_rejected(self):
        invalid = copy.deepcopy(self.registry)
        invalid["interfaces"][1]["id"] = invalid["interfaces"][0]["id"]
        with self.assertRaisesRegex(ValueError, "interfaces IDs must be unique"):
            validate_registry(invalid)


if __name__ == "__main__":
    unittest.main()
