import unittest

from c01_wp72h_swept_mesh import (
    WP72HError, _polygon_relation, screen_mesh_swept_clearance,
    screen_mesh_tolerance_matrix, _polygon_centroid,
    generate_shifted_tooth,
)


class WP72HSweptMeshTests(unittest.TestCase):
    def test_wp72g_tooth_profile_phase_is_centered_on_positive_x(self):
        for teeth, shift in ((10, 0.55), (12, 0.45), (40, -0.55), (60, -0.55)):
            profile = generate_shifted_tooth(teeth=teeth, profile_shift=shift)
            cx, cy = _polygon_centroid(profile["closed_xy_mm"])
            with self.subTest(teeth=teeth, shift=shift):
                self.assertGreater(cx, 0.0)
                self.assertLess(abs(cy), 1e-8)

    def test_polygon_relation_detects_crossing_and_containment(self):
        square = [(0, 0), (1, 0), (1, 1), (0, 1)]
        crossing = [(0.5, -0.2), (1.2, 0.5), (0.5, 1.2), (-0.2, 0.5)]
        contained = [(0.2, 0.2), (0.8, 0.2), (0.8, 0.8), (0.2, 0.8)]
        separated = [(2, 0), (3, 0), (3, 1), (2, 1)]
        self.assertTrue(_polygon_relation(square, crossing)[0])
        self.assertTrue(_polygon_relation(square, contained)[0])
        overlap, gap = _polygon_relation(square, separated)
        self.assertFalse(overlap)
        self.assertAlmostEqual(gap, 1.0, places=12)

    def test_all_four_c01_meshes_complete_sampled_mesh_cycle(self):
        meshes = (
            ((10, 60), (0.55, -0.55), 2.8),
            ((12, 60), (0.45, -0.45), 2.88),
            ((10, 40), (0.55, -0.55), 2.0),
            ((10, 60), (0.55, -0.55), 2.8),
        )
        for teeth, shifts, center in meshes:
            with self.subTest(teeth=teeth, shifts=shifts):
                result = screen_mesh_swept_clearance(
                    teeth=teeth, shifts=shifts,
                    center_distance_mm=center, phase_samples=48)
                self.assertFalse(result["sweep"]["interference"])
                self.assertEqual(result["sweep"]["status"],
                    "SWEPT_CLEARANCE_SCREEN_PASS")
                self.assertGreaterEqual(
                    result["sweep"]["minimum_boundary_gap_mm"], 0.0)
                self.assertFalse(result["release_flags"]["exact_cad_boolean"])
                self.assertFalse(result["release_flags"]["continuous_phase_proof"])
                self.assertFalse(result["release_flags"]["manufacturing_release"])

    def test_tolerance_matrix_reports_all_center_and_shift_combinations(self):
        result = screen_mesh_tolerance_matrix(
            teeth=(10, 60), shifts=(0.55, -0.55),
            center_distance_mm=2.8, phase_samples=24)
        self.assertEqual(result["case_count"], 9)
        self.assertEqual(len(result["cases"]), 9)
        self.assertEqual(
            {row["center_offset_mm"] for row in result["cases"]},
            {-0.005, 0.0, 0.005})
        self.assertEqual(
            {row["shift_perturbation"] for row in result["cases"]},
            {-0.02, 0.0, 0.02})
        for row in result["cases"]:
            self.assertIn(row["result"]["status"], (
                "SWEPT_CLEARANCE_SCREEN_PASS",
                "SWEPT_TOOTH_BODY_INTERFERENCE",
                "CLEARANCE_BELOW_FLOOR",
            ))

    def test_fail_closed_for_invalid_shift_and_sampling(self):
        with self.assertRaises(WP72HError):
            screen_mesh_swept_clearance(
                teeth=(10, 60), shifts=(0.55, -0.45),
                center_distance_mm=2.8)
        with self.assertRaises(WP72HError):
            screen_mesh_swept_clearance(
                teeth=(10, 60), shifts=(0.55, -0.55),
                center_distance_mm=2.8, phase_samples=4)


if __name__ == "__main__":
    unittest.main()
