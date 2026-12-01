import math
import unittest
from c01_wp72b_envelope import WP72BEnvelopeError, rack_rolling_envelope, generate_candidate_envelopes


class WP72BRollingEnvelopeTests(unittest.TestCase):
    def test_envelope_satisfies_rack_generation_condition(self):
        # Convex trapezoid with no vertical sides.
        outline=[[-0.8,-1.0],[-0.4,1.0],[0.4,1.0],[0.8,-1.0]]
        result=rack_rolling_envelope(rack_outline_xy_mm=outline,pitch_radius_mm=2.0,
                                     samples_per_edge=20)
        self.assertEqual(result["envelope_point_count"],84)
        self.assertLess(result["max_envelope_condition_residual_mm"],1e-12)
        self.assertTrue(all(math.isfinite(v) for p in result["envelope_xy_mm"] for v in p))
        self.assertEqual(result["status"],"RACK_ROLLING_ENVELOPE_TRACE_GENERATED")

    def test_explicitly_closed_outline_is_normalized(self):
        outline=[[-0.8,-1.0],[-0.4,1.0],[0.4,1.0],[0.8,-1.0],[-0.8,-1.0]]
        result=rack_rolling_envelope(rack_outline_xy_mm=outline,pitch_radius_mm=2.0,
                                     samples_per_edge=8)
        self.assertEqual(result["rack_outline_point_count"],4)
        self.assertEqual(result["envelope_point_count"],36)

    def test_vertical_edge_fails_closed(self):
        with self.assertRaises(WP72BEnvelopeError):
            rack_rolling_envelope(rack_outline_xy_mm=[[0,0],[0,1],[1,2],[1,0]],
                                  pitch_radius_mm=2)

    def test_degenerate_and_invalid_inputs_fail_closed(self):
        with self.assertRaises(WP72BEnvelopeError):
            rack_rolling_envelope(rack_outline_xy_mm=[[0,0],[1,1]],pitch_radius_mm=2)
        with self.assertRaises(WP72BEnvelopeError):
            rack_rolling_envelope(rack_outline_xy_mm=[[0,0],[1,1],[2,0]],
                                  pitch_radius_mm=0)

    def test_all_four_physical_mesh_instances_are_generated(self):
        meshes=[
          {"mesh_id":"MESH-10-60-A","teeth":[10,60],"center_distance_mm":2.8},
          {"mesh_id":"MESH-12-60","teeth":[12,60],"center_distance_mm":2.88},
          {"mesh_id":"MESH-10-40","teeth":[10,40],"center_distance_mm":2.0},
          {"mesh_id":"MESH-10-60-B","teeth":[10,60],"center_distance_mm":2.8},
        ]
        result=generate_candidate_envelopes(module_mm=.08,pressure_angle_deg=20,
            addendum_coefficient=1,dedendum_coefficient=1.25,
            cutter_tip_radius_coefficient=.25,mesh_instances=meshes,samples_per_edge=12)
        self.assertEqual(len(result["mesh_instances"]),4)
        self.assertTrue(all(len(m["members"])==2 for m in result["mesh_instances"]))
        self.assertFalse(result["release_flags"]["full_cycle_solid_collision"])


if __name__ == "__main__":
    unittest.main()
