import unittest
from c01_escapement_interface import (
    EscapementInterfaceError, analyze_event_ledger, release_gate,
    starter_register, validate_register
)


class EscapementInterfaceTests(unittest.TestCase):
    def setUp(self):
        self.register=starter_register("C01-ESC-A","swiss_lever_reference","WP-SQ-10-R0.1")

    def test_starter_register_preserves_all_open_interfaces(self):
        report=validate_register(self.register)
        self.assertEqual(report["interface_count"],10)
        self.assertEqual(len(report["unresolved_interfaces"]),10)
        self.assertFalse(report["interface_definition_complete"])
        self.assertFalse(report["release_ready"])

    def test_unknown_architecture_rejected(self):
        self.register["architecture_id"]="invented"
        with self.assertRaisesRegex(EscapementInterfaceError,"unsupported architecture"):
            validate_register(self.register)

    def test_missing_interface_rejected(self):
        self.register["interfaces"].pop()
        with self.assertRaisesRegex(EscapementInterfaceError,"exactly ESC-IF"):
            validate_register(self.register)

    def test_open_interface_does_not_require_fabricated_geometry(self):
        self.assertIsNone(self.register["interfaces"][0]["geometry_ref"])
        self.assertEqual(validate_register(self.register)["unresolved_interfaces"][0],"ESC-IF-01")

    def test_approved_interface_requires_geometry_reference_and_components(self):
        self.register["components"]=[
            {"component_id":"wheel","role":"escape_wheel","status":"candidate","definition":"supplied geometry","evidence_id":"EV-1","source_revision":"R1"},
            {"component_id":"pallet","role":"locking_pallet","status":"candidate","definition":"supplied geometry","evidence_id":"EV-2","source_revision":"R1"}
        ]
        item=self.register["interfaces"][1]
        item.update({"from_component_id":"wheel","to_component_id":"pallet","definition":"locking contact","evidence_id":"EV-3","source_revision":"R1","status":"reviewed"})
        with self.assertRaisesRegex(EscapementInterfaceError,"requires geometry_ref"):
            validate_register(self.register)
        item["geometry_ref"]="CAD-REF-1"
        self.assertEqual(validate_register(self.register)["unresolved_interfaces"],[x["interface_id"] for x in self.register["interfaces"] if x["status"]=="open"])

    def test_event_ledger_counts_only_explicit_advancement(self):
        components=["wheel","pallet","balance"]
        pairs=["wheel-pallet"]
        events=[
            {"event_id":"E1","cycle_id":"CYCLE-1","event_sequence":1,"component_id":"pallet","event_type":"unlock","trigger":"balance reaches unlock phase","state_before":"locked","state_after":"unlocking","advances_wheel":False,"source_revision":"R1"},
            {"event_id":"E2","cycle_id":"CYCLE-1","event_sequence":2,"component_id":"wheel","event_type":"wheel_advancement","trigger":"locking face clears","state_before":"released","state_after":"impulse","advances_wheel":True,"wheel_component_id":"wheel","wheel_angle_before_deg_unwrapped":0.0,"wheel_angle_after_deg_unwrapped":6.0,"contact_pair_id":"wheel-pallet","source_revision":"R1"},
            {"event_id":"E3","cycle_id":"CYCLE-1","event_sequence":3,"component_id":"pallet","event_type":"impulse","trigger":"impulse surfaces engage","state_before":"released","state_after":"impulse","advances_wheel":False,"contact_pair_id":"wheel-pallet","source_revision":"R1"}
        ]
        result=analyze_event_ledger(events,components,pairs)
        self.assertEqual(result["advancement_event_counts"][0]["advancement_event_count"],1)
        self.assertEqual(result["advancement_event_counts"][0]["net_unwrapped_angular_advance_deg"],6.0)
        self.assertIn("no events-per-balance-cycle",result["warning"])

    def test_impulse_cannot_be_marked_as_wheel_advancement(self):
        event={"event_id":"E1","cycle_id":"C1","event_sequence":1,"component_id":"wheel","event_type":"impulse","trigger":"x","state_before":"a","state_after":"b","advances_wheel":True,"source_revision":"R1"}
        with self.assertRaisesRegex(EscapementInterfaceError,"only wheel_advancement"):
            analyze_event_ledger([event],["wheel"],[])

    def test_advancement_requires_unwrapped_angles(self):
        event={"event_id":"E1","cycle_id":"C1","event_sequence":1,"component_id":"wheel","event_type":"wheel_advancement","trigger":"x","state_before":"a","state_after":"b","advances_wheel":True,"wheel_component_id":"wheel","wheel_angle_before_deg_unwrapped":0,"source_revision":"R1"}
        with self.assertRaisesRegex(EscapementInterfaceError,"wheel_angle_after"):
            analyze_event_ledger([event],["wheel"],[])

    def test_release_gate_stays_closed(self):
        result=release_gate(self.register)
        self.assertFalse(result["release_ready"])
        self.assertIn("architecture_not_approved",result["blockers"])


if __name__=="__main__":
    unittest.main()
