import unittest
from c01_wp72_rack import WP72Error, rack_cutter, undercut_screen, mesh_cycle_screen, profile_shift_sweep
from c01_wp71_geometry import gear


class WP72RackTests(unittest.TestCase):
    def test_rack_outline_and_pitch_dimensions(self):
        r=rack_cutter(module_mm=.08, pressure_angle_deg=20, tip_radius_coefficient=.25)
        self.assertEqual(len(r["outline_xy_mm"]),4)
        self.assertAlmostEqual(r["reference_pitch_mm"], 3.141592653589793*.08)
        self.assertGreater(r["top_land_mm"],0)
        self.assertEqual(r["outline_status"],"PARAMETRIC_RACK_CUTTER_POLYGON_CANDIDATE")

    def test_undercut_screen_distinguishes_shifted_ten_tooth_pinion(self):
        low=undercut_screen(teeth=10,pressure_angle_deg=20,addendum_coefficient=1,profile_shift=0)
        high=undercut_screen(teeth=10,pressure_angle_deg=20,addendum_coefficient=1,profile_shift=.45)
        self.assertEqual(low["status"],"UNDERCUT_RISK")
        self.assertEqual(high["status"],"NO_LIMITING_UNDERCUT_FLAG")

    def test_full_cycle_sampling_and_center_tolerance(self):
        a=gear(module_mm=.08,teeth=10,profile_shift=.45,evidence_id="WP70",source_revision="WP71")
        b=gear(module_mm=.08,teeth=60,profile_shift=-.45,evidence_id="WP70",source_revision="WP71")
        result=mesh_cycle_screen(a,b,center_distance_mm=2.8,samples=101,center_tolerance_mm=.005,backlash_allowance_mm=.01)
        self.assertEqual(len(result["tolerance_cases"]),3)
        self.assertTrue(all(x["sample_count"]==101 for x in result["tolerance_cases"]))
        self.assertIn(result["overall_status"],("ANALYTIC_SCREEN_PASS","REJECT_OR_REVISE"))

    def test_shift_sweep_is_not_automatically_selected(self):
        rows=profile_shift_sweep(teeth_a=10,teeth_b=60,module_mm=.08,pressure_angle_deg=20,shifts=[.2,.35,.45,.55])
        self.assertEqual(len(rows),4)
        self.assertTrue(all(x["selection"]=="NOT_SELECTED" for x in rows))

    def test_invalid_inputs_fail_closed(self):
        with self.assertRaises(WP72Error):
            rack_cutter(module_mm=0)
        with self.assertRaises(WP72Error):
            undercut_screen(teeth=5,pressure_angle_deg=20,addendum_coefficient=1,profile_shift=0)
        with self.assertRaises(WP72Error):
            profile_shift_sweep(teeth_a=10,teeth_b=60,module_mm=.08,pressure_angle_deg=20,shifts=[])


if __name__ == "__main__":
    unittest.main()
