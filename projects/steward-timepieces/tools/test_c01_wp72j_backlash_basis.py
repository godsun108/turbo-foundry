import unittest

from c01_wp72j_backlash_basis import (
    WP72JError, center_distance_for_backlash, operating_backlash,
)


class WP72JBacklashTests(unittest.TestCase):
    def test_reference_center_has_zero_backlash_for_zero_sum_shifts(self):
        result = operating_backlash(teeth=(10, 60), module_mm=0.08,
            center_distance_mm=2.8, profile_shifts=(0.55, -0.55))
        self.assertAlmostEqual(result["transverse_backlash_um"], 0.0, places=9)

    def test_reduced_center_distance_produces_negative_backlash(self):
        result = operating_backlash(teeth=(10, 60), module_mm=0.08,
            center_distance_mm=2.795, profile_shifts=(0.55, -0.55))
        self.assertLess(result["transverse_backlash_um"], 0)

    def test_increased_center_distance_produces_positive_backlash(self):
        result = operating_backlash(teeth=(12, 60), module_mm=0.08,
            center_distance_mm=2.885, profile_shifts=(0.45, -0.45))
        self.assertGreater(result["transverse_backlash_um"], 0)

    def test_inverse_solver_recovers_requested_backlash(self):
        result = center_distance_for_backlash(teeth=(10, 40),
            target_backlash_mm=0.002, module_mm=0.08,
            profile_shifts=(0.55, -0.55))
        self.assertAlmostEqual(result["transverse_backlash_mm"], 0.002, places=10)
        self.assertGreater(result["center_offset_mm"], 0)

    def test_non_zero_sum_shift_pair_rejected(self):
        with self.assertRaises(WP72JError):
            operating_backlash(teeth=(10, 60), center_distance_mm=2.8,
                profile_shifts=(0.5, -0.4))

    def test_below_base_distance_rejected(self):
        with self.assertRaises(WP72JError):
            operating_backlash(teeth=(10, 60), center_distance_mm=2.0)


if __name__ == "__main__":
    unittest.main()
