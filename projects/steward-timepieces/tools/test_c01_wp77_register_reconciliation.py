import copy
import unittest
from c01_wp77_register_reconciliation import (
    RegisterReconciliationError, validate_register,
)

BASE = {
    "schema_version": "1.0",
    "document_id": "C01-WP-77",
    "source_authorities": [
        {"document_id": f"C01-WP-{n}", "role": "source_of_truth"}
        for n in ("20", "21", "22", "23", "24", "36", "40", "73", "74", "75", "76")
    ],
    "traceability_chain": [
        "wp20_component_id", "wp21_axis_or_datum_id", "wp23_arbor_id",
        "wp24_support_id", "wp21_structural_member_id", "wp22_cad_bore_id"
    ],
    "crosswalk_records": [],
    "geometry_policy": {
        "unknown_value": None,
        "coordinate_scale_approved": False,
        "m0_physical_realization_approved": False
    },
    "scope_conflicts": [{
        "id": "SCOPE-MONTH-001",
        "status": "DECIDED_EXCLUDED_FROM_C01",
        "decision": "No month window or twelve-position month indication in C-01; month indication remains assigned to separate LUNAR design.",
        "authorized_by": "User/design authority direction",
        "approval_evidence": "Explicit instruction: No month window on C-01."
    }],
    "release_flags": {
        key: False for key in (
            "component_axis_crosswalk_complete", "arbor_support_crosswalk_complete",
            "cad_bore_handoff_complete", "physical_coordinates_approved",
            "m0_realization_approved", "axial_stack_approved",
            "dimensioned_assembly_validated", "manufacturing_release"
        )
    } | {"month_scope_decided": True}
}

class WP77RegisterTests(unittest.TestCase):
    def test_recorded_month_exclusion_validates(self):
        self.assertEqual(len(validate_register(BASE)), 6)

    def test_missing_authority_rejected(self):
        data = copy.deepcopy(BASE)
        data["source_authorities"].pop()
        with self.assertRaises(RegisterReconciliationError):
            validate_register(data)

    def test_month_scope_cannot_be_silently_reversed(self):
        data = copy.deepcopy(BASE)
        data["scope_conflicts"][0]["decision"] = "month window included in C-01"
        with self.assertRaises(RegisterReconciliationError):
            validate_register(data)

    def test_unapproved_geometry_cannot_be_promoted(self):
        data = copy.deepcopy(BASE)
        data["geometry_policy"]["m0_physical_realization_approved"] = True
        with self.assertRaises(RegisterReconciliationError):
            validate_register(data)

    def test_manufacturing_release_must_remain_false(self):
        data = copy.deepcopy(BASE)
        data["release_flags"]["manufacturing_release"] = True
        with self.assertRaises(RegisterReconciliationError):
            validate_register(data)

if __name__ == "__main__":
    unittest.main()
