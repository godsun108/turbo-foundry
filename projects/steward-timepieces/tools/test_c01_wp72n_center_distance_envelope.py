"""WP-72N tests for backlash-adjusted centre-distance envelope."""
import unittest

from c01_wp72n_center_distance_envelope import evaluate_center_distance_envelope


class WP72NCenterDistanceEnvelopeTests(unittest.TestCase):
    def test_actual_adjusted_profiles_are_swept_at_each_center_offset(self):
        result = evaluate_center_distance_envelope(
            mesh_id="MESH-10-60-A", teeth=(10, 60),
            profile_shifts=(0.55, -0.55), center_distance_mm=2.8,
            target_backlash_mm=0.004,
            offsets_um=(-5.0, 0.0, 5.0), phase_samples=12)
        self.assertEqual(result["member_cutter_additions_um"], [2.0, 2.0])
        self.assertEqual(
            [row["center_offset_um"] for row in result["samples"]],
            [-5.0, 0.0, 5.0])
        self.assertTrue(all("minimum_boundary_gap_um" in row
                            for row in result["samples"]))
        self.assertEqual(result["status"], "CENTER_DISTANCE_GRID_HAS_SAFE_SAMPLES")

    def test_backlash_measurement_is_reported_separately_from_clearance(self):
        result = evaluate_center_distance_envelope(
            mesh_id="MESH-10-40", teeth=(10, 40),
            profile_shifts=(0.55, -0.55), center_distance_mm=2.0,
            target_backlash_mm=0.002,
            offsets_um=(0.0,), phase_samples=12)
        self.assertAlmostEqual(result["measured_reference_pitch_backlash_um"],
                               2.0, delta=0.0004)
        self.assertIn("minimum_boundary_gap_um", result["samples"][0])
        self.assertNotEqual(
            result["measured_reference_pitch_backlash_um"],
            result["samples"][0]["minimum_boundary_gap_um"])


if __name__ == "__main__":
    unittest.main()
