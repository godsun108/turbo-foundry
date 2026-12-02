"""WP-72M integration tests for rack-adjusted profiles through swept mesh."""
import unittest

from c01_wp72h_swept_mesh import screen_mesh_swept_clearance
from c01_wp72m_adjusted_swept_mesh import validate_backlash_adjusted_mesh


class WP72MAdjustedSweptMeshTests(unittest.TestCase):
    def test_wp72h_zero_addition_default_is_identical_to_explicit_zero(self):
        args = dict(teeth=(10, 60), shifts=(0.55, -0.55),
                    center_distance_mm=2.8, phase_samples=24)
        implicit = screen_mesh_swept_clearance(**args)
        explicit = screen_mesh_swept_clearance(
            **args, profile_additions_mm=(0.0, 0.0))
        self.assertEqual(implicit["sweep"], explicit["sweep"])

    def test_actual_adjusted_profiles_are_passed_to_swept_engine(self):
        result = validate_backlash_adjusted_mesh(
            mesh_id="MESH-10-60-A", teeth=(10, 60),
            profile_shifts=(0.55, -0.55), center_distance_mm=2.8,
            target_backlash_mm=0.002, nominal_phase_samples=24,
            convergence_resolutions=(12, 24), tolerance_phase_samples=12)
        self.assertEqual(result["member_cutter_additions_mm"], [0.001, 0.001])
        self.assertTrue(result["release_flags"]["actual_wp72l_rack_adjusted_profiles_swept"])
        self.assertAlmostEqual(result["wp72l_reference_pitch_backlash_mm"], 0.002, delta=4e-7)
        self.assertIn("nominal_sweep", result)
        self.assertIn("minimum_boundary_gap_mm", result["nominal_sweep"])

    def test_backlash_and_sampled_boundary_gap_are_distinct_metrics(self):
        result = validate_backlash_adjusted_mesh(
            mesh_id="MESH-10-40", teeth=(10, 40),
            profile_shifts=(0.55, -0.55), center_distance_mm=2.0,
            target_backlash_mm=0.001, nominal_phase_samples=12,
            convergence_resolutions=(12, 24), tolerance_phase_samples=12)
        self.assertTrue(result["measurement_separation"]
                        ["reference_pitch_backlash_is_not_sampled_minimum_boundary_gap"])
        self.assertIn("wp72l_reference_pitch_backlash_mm", result)
        self.assertIn("nominal_sweep", result)

    def test_invalid_negative_cutter_addition_rejected(self):
        with self.assertRaises(ValueError):
            screen_mesh_swept_clearance(
                teeth=(10, 60), shifts=(0.55, -0.55),
                center_distance_mm=2.8, profile_additions_mm=(-0.001, 0.0))


if __name__ == "__main__":
    unittest.main()
