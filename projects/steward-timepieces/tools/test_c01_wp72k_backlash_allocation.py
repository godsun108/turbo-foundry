"""Regression tests for WP-72K reference-pitch backlash allocation."""
import unittest

from c01_wp72k_backlash_allocation import (
    WP72KError, allocate_reference_pitch_backlash,
)


class WP72KBacklashAllocationTests(unittest.TestCase):
    def test_symmetric_allocation_closes_pair_backlash(self):
        result = allocate_reference_pitch_backlash(
            teeth=(10, 60), profile_shifts=(0.55, -0.55),
            target_backlash_mm=0.002)
        self.assertAlmostEqual(result["achieved_reference_pitch_backlash_mm"], 0.002)
        self.assertAlmostEqual(
            sum(m["rack_cutter_tooth_thickness_addition_mm"] for m in result["members"]),
            0.002)
        self.assertAlmostEqual(
            result["members"][0]["rack_cutter_each_flank_outward_offset_mm"],
            0.0005)

    def test_member_gear_tooth_thickness_reduces_by_allocation(self):
        result = allocate_reference_pitch_backlash(
            teeth=(12, 60), profile_shifts=(0.45, -0.45),
            target_backlash_mm=0.004)
        for member in result["members"]:
            self.assertAlmostEqual(
                member["baseline_reference_pitch_tooth_thickness_mm"]
                - member["resulting_reference_pitch_gear_tooth_thickness_mm"],
                member["rack_cutter_tooth_thickness_addition_mm"])

    def test_asymmetric_allocation_is_supported(self):
        result = allocate_reference_pitch_backlash(
            teeth=(10, 40), profile_shifts=(0.55, -0.55),
            target_backlash_mm=0.003, allocation=(0.7, 0.3))
        self.assertAlmostEqual(
            result["members"][0]["rack_cutter_tooth_thickness_addition_mm"], 0.0021)
        self.assertAlmostEqual(
            result["members"][1]["rack_cutter_tooth_thickness_addition_mm"], 0.0009)

    def test_zero_target_preserves_baseline_thickness(self):
        result = allocate_reference_pitch_backlash(
            teeth=(10, 60), profile_shifts=(0.55, -0.55),
            target_backlash_mm=0.0)
        self.assertAlmostEqual(result["achieved_reference_pitch_backlash_mm"], 0.0)

    def test_rejects_non_zero_sum_profile_shifts(self):
        with self.assertRaises(WP72KError):
            allocate_reference_pitch_backlash(
                teeth=(10, 60), profile_shifts=(0.5, -0.4),
                target_backlash_mm=0.002)

    def test_rejects_invalid_allocation(self):
        with self.assertRaises(WP72KError):
            allocate_reference_pitch_backlash(
                teeth=(10, 60), profile_shifts=(0.5, -0.5),
                target_backlash_mm=0.002, allocation=(0.5, 0.4))

    def test_rejects_nonpositive_resulting_tooth_thickness(self):
        with self.assertRaises(WP72KError):
            allocate_reference_pitch_backlash(
                teeth=(10, 60), profile_shifts=(0.0, 0.0),
                target_backlash_mm=0.3, module_mm=0.08)


if __name__ == "__main__":
    unittest.main()
