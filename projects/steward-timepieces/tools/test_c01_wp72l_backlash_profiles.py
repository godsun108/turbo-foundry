"""WP-72L tests for actual rack-cutter backlash profile modification."""
import unittest

from c01_wp72l_backlash_profiles import (
    WP72LError, generate_backlash_adjusted_member,
    generate_backlash_adjusted_mesh, measure_reference_pitch_tooth_thickness,
)
from c01_wp72g_shifted_rack import generate_shifted_tooth


class WP72LBacklashProfileTests(unittest.TestCase):
    def test_zero_backlash_parameter_preserves_wp72g_profile(self):
        baseline = generate_shifted_tooth(teeth=10, profile_shift=0.55)
        adjusted = generate_backlash_adjusted_member(
            teeth=10, profile_shift=0.55,
            rack_cutter_tooth_thickness_addition_mm=0.0)
        self.assertEqual(baseline["closed_xy_mm"], adjusted["closed_xy_mm"])
        self.assertTrue(adjusted["reference_pitch_thickness_match"])

    def test_actual_cutter_widening_reduces_measured_gear_tooth_thickness(self):
        baseline = generate_backlash_adjusted_member(
            teeth=10, profile_shift=0.55,
            rack_cutter_tooth_thickness_addition_mm=0.0)
        adjusted = generate_backlash_adjusted_member(
            teeth=10, profile_shift=0.55,
            rack_cutter_tooth_thickness_addition_mm=0.001)
        measured_delta = (
            baseline["reference_pitch_measurement"]["reference_pitch_tooth_thickness_mm"]
            - adjusted["reference_pitch_measurement"]["reference_pitch_tooth_thickness_mm"])
        self.assertAlmostEqual(measured_delta, 0.001, delta=2e-7)
        self.assertNotEqual(baseline["closed_xy_mm"], adjusted["closed_xy_mm"])

    def test_small_pinion_and_wheel_profiles_match_reference_thickness(self):
        for teeth, shift in ((10, 0.55), (60, -0.55), (12, 0.45), (40, -0.55)):
            with self.subTest(teeth=teeth, shift=shift):
                profile = generate_backlash_adjusted_member(
                    teeth=teeth, profile_shift=shift,
                    rack_cutter_tooth_thickness_addition_mm=0.001)
                self.assertEqual(profile["status"], "SHIFTED_PROFILE_2D_SCREEN_PASS")
                self.assertTrue(profile["reference_pitch_thickness_match"])
                self.assertLess(abs(profile["reference_pitch_thickness_residual_mm"]), 2e-7)

    def test_pair_level_two_micrometre_target_closes_from_generated_profiles(self):
        result = generate_backlash_adjusted_mesh(
            mesh_id="MESH-10-60-A", teeth=(10, 60),
            profile_shifts=(0.55, -0.55), target_backlash_mm=0.002,
            center_distance_mm=2.8)
        self.assertEqual(result["status"], "WP72L_PROFILE_AND_REFERENCE_THICKNESS_PASS")
        self.assertAlmostEqual(
            result["measured_reference_pitch_backlash_mm"], 0.002, delta=4e-7)
        self.assertTrue(result["release_flags"]["actual_rack_cutter_width_modified"])

    def test_asymmetric_allocation_closes_pair_budget(self):
        result = generate_backlash_adjusted_mesh(
            mesh_id="MESH-10-40", teeth=(10, 40),
            profile_shifts=(0.55, -0.55), target_backlash_mm=0.003,
            allocation=(0.7, 0.3), center_distance_mm=2.0)
        self.assertAlmostEqual(
            result["measured_reference_pitch_backlash_mm"], 0.003, delta=4e-7)

    def test_measurement_rejects_profile_without_two_pitch_intersections(self):
        with self.assertRaises(WP72LError):
            measure_reference_pitch_tooth_thickness({
                "closed_xy_mm": [[1, 0], [2, 0], [2, 1], [1, 1]],
                "pitch_radius_mm": 0.5,
            })


if __name__ == "__main__":
    unittest.main()
