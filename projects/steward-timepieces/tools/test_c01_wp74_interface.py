"""Tests for the WP-74 P0 functional interface register validator."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from c01_wp74_interface import validate_register


REGISTER = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "c01-wp74-p0-interface-register.json"
)


class TestWP74InterfaceRegister(unittest.TestCase):
    def setUp(self) -> None:
        self.data = json.loads(REGISTER.read_text(encoding="utf-8"))

    def test_initial_register_is_structurally_valid(self) -> None:
        self.assertEqual(validate_register(self.data), [])

    def test_duplicate_component_id_is_rejected(self) -> None:
        self.data["components"].append(dict(self.data["components"][0]))
        errors = validate_register(self.data)
        self.assertTrue(any("duplicate component id" in item for item in errors))

    def test_unknown_interface_endpoint_is_rejected(self) -> None:
        self.data["interfaces"][0]["to"] = "P0-NOT-DEFINED"
        errors = validate_register(self.data)
        self.assertTrue(any("unknown target component" in item for item in errors))

    def test_released_geometry_requires_dimensions(self) -> None:
        self.data["components"][0]["geometry_status"] = "released"
        errors = validate_register(self.data)
        self.assertTrue(any("released geometry requires XY and Z dimensions" in item for item in errors))

    def test_released_interface_requires_source_and_datum(self) -> None:
        self.data["interfaces"][0]["status"] = "released"
        self.data["interfaces"][0]["geometry_status"] = "released"
        errors = validate_register(self.data)
        self.assertTrue(any("released interface requires datum_ref and source_ref" in item for item in errors))

    def test_initial_baseline_cannot_claim_manufacturing_release(self) -> None:
        self.data["release_flags"]["manufacturing_release"] = True
        errors = validate_register(self.data)
        self.assertTrue(any("manufacturing_release must remain false" in item for item in errors))


if __name__ == "__main__":
    unittest.main()
