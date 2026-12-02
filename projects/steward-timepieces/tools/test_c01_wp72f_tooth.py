import unittest
from c01_wp72f_tooth import (
    WP72FToothError, classify_cutter_material_side,
    generate_c01_mesh_tooth_candidates, generate_single_tooth_profile,
    rack_cutter_downward, validate_closed_tooth_polygon,
)


class WP72FToothTests(unittest.TestCase):
    def test_cutter_points_down_and_excludes_upper_base_land(self):
        cutter = rack_cutter_downward()
        self.assertLess(cutter["tip_y_mm"], 0)
        self.assertGreater(cutter["base_y_mm"], 0)
        self.assertEqual(cutter["excluded_boundary"], "upper_base_land")
        self.assertEqual(cutter["material_convention"],
                         "CUTTER_TOOTH_POINTS_DOWNWARD_GEAR_CENTER_BELOW_RACK")
        self.assertGreater(cutter["tip_land_width_mm"], 0)

    def test_material_side_is_independently_classified_on_both_flanks(self):
        profile = generate_single_tooth_profile(teeth=40)
        left = profile["material_side"]["left_flank"]
        right = profile["material_side"]["right_flank"]
        self.assertEqual(left["status"], "MATERIAL_SIDE_CLASSIFIED")
        self.assertEqual(right["status"], "MATERIAL_SIDE_CLASSIFIED")
        self.assertNotEqual(left["cutter_material_side"],
                            right["cutter_material_side"])
        self.assertTrue(profile["material_side"]["same_cutter_material_side"])

    def test_large_pinion_flanks_match_independent_cartesian_involute(self):
        for teeth in (40, 60):
            with self.subTest(teeth=teeth):
                profile = generate_single_tooth_profile(teeth=teeth)
                self.assertLess(profile["max_valid_branch_involute_error_mm"], 1e-9)
                self.assertFalse(profile["undercut_risk"])
                self.assertEqual(profile["status"],
                                 "PROVISIONAL_CLOSED_TOOTH_PROFILE_PASS")

    def test_small_pinion_undercut_is_rejected_not_hidden(self):
        for teeth in (10, 12):
            with self.subTest(teeth=teeth):
                profile = generate_single_tooth_profile(teeth=teeth)
                self.assertTrue(profile["undercut_risk"])
                self.assertEqual(profile["status"], "REJECT_UNDERCUT_RISK")
                self.assertGreater(profile["rack_flank_to_involute_join_y_mm"],
                                   profile["base_circle_branch_y_mm"])
                self.assertLess(profile["left_join_gap_mm"], 1e-9)
                self.assertLess(profile["right_join_gap_mm"], 1e-9)

    def test_closed_profiles_have_correct_root_and_addendum_radii(self):
        for teeth in (10, 12, 40, 60):
            with self.subTest(teeth=teeth):
                profile = generate_single_tooth_profile(teeth=teeth)
                self.assertLess(profile["left_root_radius_error_mm"], 1e-9)
                self.assertLess(profile["right_root_radius_error_mm"], 1e-9)
                self.assertGreater(profile["integrity"]["signed_area_mm2"], 0)
                self.assertEqual(profile["integrity"]["status"],
                                 "CLOSED_SIMPLE_TOOTH_POLYGON_PASS")

    def test_all_four_physical_mesh_instances_cover_eight_members(self):
        meshes = [
            {"mesh_id": "MESH-10-60-A", "teeth": [10, 60], "center_distance_mm": 2.8},
            {"mesh_id": "MESH-12-60", "teeth": [12, 60], "center_distance_mm": 2.88},
            {"mesh_id": "MESH-10-40", "teeth": [10, 40], "center_distance_mm": 2.0},
            {"mesh_id": "MESH-10-60-B", "teeth": [10, 60], "center_distance_mm": 2.8},
        ]
        result = generate_c01_mesh_tooth_candidates(mesh_instances=meshes)
        self.assertEqual(len(result["mesh_instances"]), 4)
        self.assertEqual(sum(len(m["members"]) for m in result["mesh_instances"]), 8)
        self.assertFalse(result["release_flags"]["shifted_pinion_profiles_validated"])
        self.assertFalse(result["release_flags"]["swept_solid_boolean_validation"])

    def test_invalid_cutter_dimensions_fail_closed(self):
        with self.assertRaises(WP72FToothError):
            rack_cutter_downward(module_mm=0)
        with self.assertRaises(WP72FToothError):
            rack_cutter_downward(tip_radius_coefficient=0)
        with self.assertRaises(WP72FToothError):
            generate_single_tooth_profile(teeth=5)


if __name__ == "__main__":
    unittest.main()
