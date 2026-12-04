"""WP-72R adaptive full-planform refinement tests."""
import unittest

from c01_wp72r_adaptive_planform import (
    build_refinement_phase_grid,
    refine_full_planform_case,
)


class WP72RAdaptivePlanformTests(unittest.TestCase):
    def test_refinement_grid_preserves_cycle_and_wraps_local_window(self):
        grid = build_refinement_phase_grid(
            teeth=(10, 60), center_phase_rad=0.001,
            half_width_rad=0.02, base_samples=12,
            points_per_window=9,
            retained_phase_angles_rad=[0.123456],
        )
        pitch = 2.0 * 3.141592653589793 / 10
        self.assertEqual(grid[0], 0.0)
        self.assertAlmostEqual(grid[-1], pitch, places=12)
        self.assertEqual(grid, sorted(set(grid)))
        self.assertIn(0.123456, grid)
        for index in range(13):
            expected = pitch if index == 12 else round(pitch * index / 12, 14)
            self.assertIn(expected, grid)

    def test_refinement_grid_rejects_even_local_point_count(self):
        with self.assertRaises(ValueError):
            build_refinement_phase_grid(
                teeth=(10, 60), center_phase_rad=0.1,
                half_width_rad=0.01, points_per_window=8,
            )

    def test_one_case_runs_coarse_and_local_refinement(self):
        result = refine_full_planform_case(
            mesh_id="MESH-10-60-A", teeth=(10, 60),
            shifts=(0.55, -0.55), center_distance_mm=2.8,
            target_backlash_mm=0.004, base_samples=12,
            refinement_levels=1, points_per_window=9,
        )
        self.assertIn(result["status"], (
            "WP72R_EMPIRICAL_PHASE_MINIMUM_STABLE",
            "WP72R_PHASE_REFINEMENT_UNRESOLVED",
            "WP72R_REJECT_OR_UNRESOLVED_COARSE_SCREEN",
            "WP72R_REJECT_SAMPLED_INTERFERENCE",
            "WP72R_REJECT_PROFILE_GATE",
        ))
        if result["status"] in (
            "WP72R_EMPIRICAL_PHASE_MINIMUM_STABLE",
            "WP72R_PHASE_REFINEMENT_UNRESOLVED",
        ):
            self.assertEqual(len(result["refinement_history"]), 2)
            self.assertGreater(result["final_phase_pose_count"], 13)
            self.assertFalse(result["release_flags"]["continuous_phase_proof"])


if __name__ == "__main__":
    unittest.main()
