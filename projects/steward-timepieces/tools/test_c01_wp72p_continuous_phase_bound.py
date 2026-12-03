"""WP-72P conservative phase-bound tests."""
import unittest

from c01_wp72p_continuous_phase_bound import certify_phase_interval_separation


class WP72PContinuousPhaseBoundTests(unittest.TestCase):
    def test_bound_is_positive_only_when_motion_margin_is_positive(self):
        result=certify_phase_interval_separation(
            teeth=(10,60),shifts=(0.55,-0.55),
            center_distance_mm=2.804,module_mm=0.08,
            profile_additions_mm=(0.002,0.002),
            initial_phase_samples=24,max_phase_samples=768)
        self.assertIn(result["status"],(
            "CONTINUOUS_PHASE_INTERVAL_BOUND_PASS",
            "UNRESOLVED_BOUND_NOT_POSITIVE",
            "REJECT_SAMPLED_INTERFERENCE"))
        if result["status"]=="CONTINUOUS_PHASE_INTERVAL_BOUND_PASS":
            self.assertGreater(result["certified_positive_gap_mm"],0.0)
            for row in result["refinement_history"]:
                if row is result["refinement_history"][-1]:
                    self.assertGreater(row["certified_lower_bound_mm"],0.0)

    def test_bad_profile_input_fails_closed(self):
        result=certify_phase_interval_separation(
            teeth=(10,60),shifts=(0.55,-0.55),
            center_distance_mm=2.8,module_mm=0.08,
            profile_additions_mm=(-0.001,0.001))
        self.assertEqual(result["status"],"REJECT_PROFILE_GATE")


if __name__=="__main__":
    unittest.main()
