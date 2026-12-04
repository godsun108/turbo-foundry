import unittest
from c01_wp72a_geometry import (WP72AGeometryError, rounded_polygon,
    rack_cutter_with_fillet, backlash_tolerance_stack)


class WP72ARoundedRackTests(unittest.TestCase):
    def test_circular_fillet_is_applied_to_all_rack_corners(self):
        result = rack_cutter_with_fillet(module_mm=0.08, tip_radius_coefficient=0.25,
                                         samples_per_corner=8)
        self.assertEqual(result["fillet_count"], 4)
        self.assertEqual(result["corner_arc_status"], "CIRCULAR_CORNER_FILLETS_CONSTRUCTED")
        self.assertGreater(len(result["filleted_outline_xy_mm"]), 4)
        self.assertAlmostEqual(result["corner_radius_mm"], 0.02)

    def test_zero_radius_preserves_polygon(self):
        result = rounded_polygon([[0,0],[0,2],[2,2],[2,0]], 0)
        self.assertEqual(result["fillet_count"], 0)
        self.assertEqual(len(result["vertices_xy"]), 4)

    def test_rejects_concave_or_overlapping_corner_geometry(self):
        with self.assertRaises(WP72AGeometryError):
            rounded_polygon([[0,0],[2,0],[1,1],[2,2],[0,2]], 0.1)
        with self.assertRaises(WP72AGeometryError):
            rounded_polygon([[0,0],[0,1],[1,1],[1,0]], 0.6)

    def test_backlash_worst_case_and_rss_are_distinct(self):
        result = backlash_tolerance_stack(nominal_backlash_mm=0.02, pressure_angle_deg=20,
            gear_a_tooth_thickness_tol_mm=0.002, gear_b_tooth_thickness_tol_mm=0.002,
            center_distance_tol_mm=0.005, gear_a_radial_runout_mm=0.003,
            gear_b_radial_runout_mm=0.003, cumulative_pitch_tol_mm=0.001)
        self.assertGreater(result["worst_case_total_half_width_mm"],
                           result["rss_total_half_width_mm"])
        self.assertEqual(result["status"], "BUDGET_CALCULATED_NOT_QUALIFIED")

    def test_negative_worst_case_backlash_fails_closed(self):
        result = backlash_tolerance_stack(nominal_backlash_mm=0.001, pressure_angle_deg=20,
            gear_a_tooth_thickness_tol_mm=0.01, gear_b_tooth_thickness_tol_mm=0.01,
            center_distance_tol_mm=0, gear_a_radial_runout_mm=0,
            gear_b_radial_runout_mm=0)
        self.assertEqual(result["status"], "REJECT_NEGATIVE_WORST_CASE_BACKLASH")


if __name__ == "__main__":
    unittest.main()
