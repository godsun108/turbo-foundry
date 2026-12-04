import unittest
from c01_wp72g_shifted_rack import (
    WP72GError, generate_c01_shifted_candidates, generate_shifted_tooth,
    screen_shifted_mesh, shifted_envelope_point,
)


class WP72GShiftedRackTests(unittest.TestCase):
    def test_shifted_transform_preserves_reference_base_circle(self):
        for teeth, shift in ((10, 0.55), (12, 0.45), (40, -0.55), (60, -0.55)):
            with self.subTest(teeth=teeth, shift=shift):
                profile = generate_shifted_tooth(teeth=teeth, profile_shift=shift)
                self.assertAlmostEqual(profile["base_radius_mm"],
                    profile["pitch_radius_mm"] * __import__("math").cos(__import__("math").radians(20)),
                    places=12)
                self.assertLess(profile["max_involute_error_mm"], 1e-8)

    def test_small_pinion_zero_shift_remains_rejected(self):
        for teeth in (10, 12):
            with self.subTest(teeth=teeth):
                profile = generate_shifted_tooth(teeth=teeth, profile_shift=0.0)
                self.assertTrue(profile["undercut_risk"])
                self.assertEqual(profile["status"], "REJECT_SHIFTED_PROFILE_SCREEN")

    def test_derived_positive_shifts_recover_small_pinion_root_branch(self):
        for teeth, shift in ((10, 0.55), (12, 0.45)):
            with self.subTest(teeth=teeth, shift=shift):
                profile = generate_shifted_tooth(teeth=teeth, profile_shift=shift)
                self.assertFalse(profile["undercut_risk"])
                self.assertEqual(profile["status"], "SHIFTED_PROFILE_2D_SCREEN_PASS")
                self.assertLess(profile["left_join_gap_mm"], 1e-9)
                self.assertLess(profile["right_join_gap_mm"], 1e-9)
                self.assertLess(profile["root_radius_error_mm"], 1e-9)
                self.assertTrue(profile["material_side_opposed"])
                self.assertGreater(profile["integrity"]["signed_area_mm2"], 0)

    def test_negative_shift_wheels_keep_valid_flank_and_root_connection(self):
        for teeth, shift in ((40, -0.55), (60, -0.55)):
            with self.subTest(teeth=teeth, shift=shift):
                profile = generate_shifted_tooth(teeth=teeth, profile_shift=shift)
                self.assertEqual(profile["status"], "SHIFTED_PROFILE_2D_SCREEN_PASS")
                self.assertLess(profile["max_involute_error_mm"], 1e-8)

    def test_all_four_meshes_pass_analytical_contact_and_tip_root_screen(self):
        result = generate_c01_shifted_candidates()
        self.assertEqual(len(result["mesh_instances"]), 4)
        self.assertEqual(len(result["unique_profiles"]), 5)  # 60T appears with two distinct shifts
        for mesh in result["mesh_instances"]:
            with self.subTest(mesh=mesh["mesh_id"]):
                self.assertEqual(mesh["status"], "PASS")
                screen = mesh["mesh_screen"]
                self.assertGreater(screen["transverse_contact_ratio"], 1.0)
                self.assertGreater(min(screen["tip_to_mate_root_clearance_mm"]), 0.0)
                self.assertAlmostEqual(sum(screen["profile_shifts"]), 0.0, places=12)
        self.assertFalse(result["release_flags"]["swept_solid_boolean"])
        self.assertFalse(result["release_flags"]["continuous_phase_body_clearance"])
        self.assertFalse(result["release_flags"]["manufacturing_release"])

    def test_shifted_mesh_rejects_nonzero_sum_and_invalid_input(self):
        with self.assertRaises(WP72GError):
            screen_shifted_mesh(teeth=(10, 60), shifts=(0.55, -0.45))
        with self.assertRaises(WP72GError):
            generate_shifted_tooth(teeth=10, profile_shift=float("nan"))


if __name__ == "__main__":
    unittest.main()
