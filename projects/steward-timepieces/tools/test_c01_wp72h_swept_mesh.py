import unittest

from c01_wp72h_swept_mesh import (
    WP72HError, _polygon_relation, screen_mesh_swept_clearance,
    screen_mesh_tolerance_matrix, generate_c01_wp72h_validation,
)


class WP72HSweptMeshTests(unittest.TestCase):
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

    def test_all_four_meshes_pass_sweep_convergence_and_tolerance_matrix(self):
        result = generate_c01_wp72h_validation(
            phase_samples=96, tolerance_phase_samples=24)
        self.assertEqual(result["status"], "PROVISIONAL_SWEPT_2D_GATE_PASS")
        self.assertEqual(len(result["mesh_instances"]), 4)
        for mesh in result["mesh_instances"]:
            with self.subTest(mesh=mesh["mesh_id"]):
                self.assertEqual(mesh["status"], "PASS")
                self.assertFalse(mesh["nominal_sweep"]["interference"])
                self.assertGreaterEqual(
                    mesh["nominal_sweep"]["minimum_boundary_gap_mm"], 0.0)
                self.assertEqual(
                    mesh["phase_convergence"]["status"],
                    "PHASE_RESOLUTION_STABLE_SCREEN")
                self.assertEqual(
                    mesh["tolerance_matrix"]["status"],
                    "TOLERANCE_MATRIX_SCREEN_PASS")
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
