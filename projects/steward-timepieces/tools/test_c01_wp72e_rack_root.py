import unittest
from c01_wp72a_geometry import rack_cutter_with_fillet
from c01_wp72e_rack_root import (
    WP72ERackRootError, active_cutter_chain, rack_generated_root_trace,
    generate_c01_root_trace_candidates,
)


class WP72ERackRootTests(unittest.TestCase):
    def setUp(self):
        self.cutter=rack_cutter_with_fillet(module_mm=.08,
            pressure_angle_deg=20,addendum_coefficient=1.0,
            dedendum_coefficient=1.25,tip_radius_coefficient=.25,
            samples_per_corner=16)

    def test_active_chain_excludes_backing_edge(self):
        result=active_cutter_chain(self.cutter["filleted_outline_xy_mm"])
        chain=result["active_boundary_xy_mm"]
        self.assertGreaterEqual(len(chain),4)
        self.assertEqual(result["status"],"ACTIVE_CUTTER_BOUNDARY_EXTRACTED")
        bottom=min(p[1] for p in self.cutter["filleted_outline_xy_mm"])
        self.assertFalse(any(abs(a[1]-bottom)<1e-10 and abs(b[1]-bottom)<1e-10
                             for a,b in zip(chain,chain[1:])))

    def test_root_envelope_trace_has_small_kinematic_residual(self):
        result=rack_generated_root_trace(
            cutter_outline_xy_mm=self.cutter["filleted_outline_xy_mm"],
            pitch_radius_mm=.4,samples_per_segment=6,derivative_check_samples=3)
        self.assertEqual(result["status"],"RACK_GENERATED_ROOT_ENVELOPE_TRACE_ONLY")
        self.assertGreater(result["trace_point_count"],20)
        self.assertLessEqual(result["max_envelope_condition_residual_mm2"],1e-10)
        self.assertLessEqual(result["max_finite_difference_tangent_alignment_error"],1e-5)
        self.assertIn("no cutter/blank Boolean subtraction", " ".join(result["limitations"]))

    def test_near_vertical_active_edge_fails_closed(self):
        with self.assertRaises(WP72ERackRootError):
            rack_generated_root_trace(cutter_outline_xy_mm=[
                [-1,-1],[-1,1],[1,1],[1,-1]],pitch_radius_mm=1)

    def test_all_four_mesh_instances_generate_both_members(self):
        meshes=[
            {"mesh_id":"MESH-10-60-A","teeth":[10,60],"center_distance_mm":2.8},
            {"mesh_id":"MESH-12-60","teeth":[12,60],"center_distance_mm":2.88},
            {"mesh_id":"MESH-10-40","teeth":[10,40],"center_distance_mm":2.0},
            {"mesh_id":"MESH-10-60-B","teeth":[10,60],"center_distance_mm":2.8},
        ]
        result=generate_c01_root_trace_candidates(module_mm=.08,
            pressure_angle_deg=20,addendum_coefficient=1.0,
            dedendum_coefficient=1.25,cutter_tip_radius_coefficient=.25,
            mesh_instances=meshes,samples_per_segment=4)
        self.assertEqual(len(result["mesh_instances"]),4)
        self.assertTrue(all(len(m["members"])==2 for m in result["mesh_instances"]))
        self.assertFalse(result["release_flags"]["closed_gear_tooth_profiles"])
        self.assertFalse(result["release_flags"]["cutter_boolean_validation"])


if __name__ == "__main__":
    unittest.main()
