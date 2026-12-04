"""WP-72O fine-grid centre-distance refinement tests."""
import unittest

from c01_wp72o_center_distance_refinement import (
    _refinement_offsets, generate_c01_wp72o_refinement,
)


class WP72OCenterDistanceRefinementTests(unittest.TestCase):
    def test_refinement_grids_are_finite_ordered_and_finely_spaced(self):
        for target in (0.001, 0.002, 0.003, 0.004):
            offsets = _refinement_offsets(target)
            self.assertEqual(len(offsets), 17)
            self.assertEqual(tuple(sorted(offsets)), offsets)
            self.assertAlmostEqual(offsets[1] - offsets[0], 0.25)
    
    def test_small_case_reports_actual_profiles_and_boundary_bracket(self):
        # A single mesh and target are exercised through the underlying WP-72N
        # evaluator in CI; full 16-case matrix is reserved for the report.
        from c01_wp72n_center_distance_envelope import evaluate_center_distance_envelope
        offsets = _refinement_offsets(0.001)
        result = evaluate_center_distance_envelope(
            mesh_id="MESH-10-60-A", teeth=(10, 60),
            profile_shifts=(0.55, -0.55), center_distance_mm=2.8,
            target_backlash_mm=0.001, offsets_um=offsets,
            phase_samples=12)
        self.assertEqual(result["member_cutter_additions_um"], [0.5, 0.5])
        self.assertEqual(len(result["samples"]), 17)
        self.assertTrue(all("minimum_boundary_gap_um" in row
                            for row in result["samples"]))


if __name__ == "__main__":
    unittest.main()
