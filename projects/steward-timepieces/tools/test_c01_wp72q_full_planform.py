"""WP-72Q full-circumference 2-D gear-planform tests."""
import unittest

from c01_wp72q_full_planform import screen_full_gear_planform


class WP72QFullPlanformTests(unittest.TestCase):
    def test_all_teeth_and_root_disks_are_represented(self):
        result = screen_full_gear_planform(
            teeth=(10, 60), shifts=(0.55, -0.55),
            center_distance_mm=2.8, module_mm=0.08,
            profile_additions_mm=(0.002, 0.002),
            phase_samples=12,
        )
        self.assertIn(result["status"], (
            "FULL_GEAR_PLANFORM_SAMPLED_SCREEN_PASS",
            "FULL_GEAR_ROOT_DISK_INTERFERENCE",
            "FULL_GEAR_TOOTH_ROOT_INTERFERENCE",
            "FULL_GEAR_TOOTH_TOOTH_INTERFERENCE",
            "REJECT_PROFILE_GATE",
        ))
        if result["status"] == "FULL_GEAR_PLANFORM_SAMPLED_SCREEN_PASS":
            self.assertEqual(result["full_tooth_polygons_per_phase"], 70)
            self.assertEqual(result["tooth_count_pair"], [10, 60])
            self.assertGreater(result["root_circle_checks"], 0)
            self.assertGreater(result["all_tooth_pair_candidates"], 0)
            self.assertGreater(result["minimum_conservative_sampled_gap_mm"], 0)

    def test_explicit_full_cycle_phase_grid_reports_each_pose(self):
        from math import pi
        pitch = 2.0 * pi / 10
        phases = [pitch * index / 48 for index in range(49)]
        result = screen_full_gear_planform(
            teeth=(10, 60), shifts=(0.55, -0.55),
            center_distance_mm=2.8, module_mm=0.08,
            profile_additions_mm=(0.002, 0.002),
            phase_samples=48,
            phase_angles_rad=phases,
        )
        self.assertEqual(result["phase_grid_kind"], "explicit_adaptive_full_cycle")
        self.assertEqual(result["phase_pose_count"], 49)
        self.assertEqual(len(result["phase_gap_profile_mm"]), 49)

    def test_invalid_phase_resolution_rejected(self):
        with self.assertRaises(ValueError):
            screen_full_gear_planform(
                teeth=(10, 60), shifts=(0.55, -0.55),
                center_distance_mm=2.8, module_mm=0.08,
                profile_additions_mm=(0.002, 0.002),
                phase_samples=2,
            )


if __name__ == "__main__":
    unittest.main()
