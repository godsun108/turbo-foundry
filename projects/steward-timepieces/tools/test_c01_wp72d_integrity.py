import math
import unittest
from c01_wp72c_closed_profile import closed_involute_gear_profile
from c01_wp72d_integrity import (
    WP72DIntegrityError, validate_simple_polygon,
    independent_involute_coordinate_check, phase_resolved_mesh_sweep,
)


class WP72DIntegrityTests(unittest.TestCase):
    def test_simple_polygon_passes(self):
        result=validate_simple_polygon([[0,0],[2,0],[2,1],[0,1]])
        self.assertEqual(result["status"],"SIMPLE_POLYGON_PASS")
        self.assertAlmostEqual(result["signed_area_mm2"],2.0)

    def test_bow_tie_self_intersection_rejected(self):
        with self.assertRaises(WP72DIntegrityError):
            validate_simple_polygon([[0,0],[2,2],[0,2],[2,0]])

    def test_duplicate_adjacent_vertex_rejected(self):
        with self.assertRaises(WP72DIntegrityError):
            validate_simple_polygon([[0,0],[1,0],[1,0],[0,1]])

    def test_independent_cartesian_involute_agrees(self):
        for teeth in (10,12,40,60):
            result=independent_involute_coordinate_check(
                module_mm=.08,teeth=teeth,pressure_angle_deg=20,samples=20)
            self.assertEqual(result["status"],"INDEPENDENT_FORMULA_AGREEMENT")
            self.assertLessEqual(result["max_coordinate_difference_mm"],1e-10)

    def test_phase_sweep_reports_three_center_distance_cases(self):
        a=closed_involute_gear_profile(module_mm=.08,teeth=10,
            pressure_angle_deg=20,flank_samples=5,tip_arc_samples=2,root_arc_samples=3)
        b=closed_involute_gear_profile(module_mm=.08,teeth=60,
            pressure_angle_deg=20,flank_samples=5,tip_arc_samples=2,root_arc_samples=3)
        result=phase_resolved_mesh_sweep(profile_a=a["closed_xy_mm"],
            profile_b=b["closed_xy_mm"],teeth_a=10,teeth_b=60,
            nominal_center_distance_mm=2.8,center_distance_half_tolerance_mm=.005,
            phase_samples=8)
        self.assertEqual([x["center_case"] for x in result["center_distance_cases"]],
                         ["minimum","nominal","maximum"])
        self.assertTrue(all(x["phase_samples"]==8 for x in result["center_distance_cases"]))
        self.assertTrue(all(math.isfinite(x["minimum_sampled_boundary_clearance_mm"])
                            for x in result["center_distance_cases"]))

    def test_phase_sweep_detects_obvious_overlap(self):
        square=[[-1,-1],[1,-1],[1,1],[-1,1]]
        result=phase_resolved_mesh_sweep(profile_a=square,profile_b=square,
            teeth_a=10,teeth_b=10,nominal_center_distance_mm=1.0,
            center_distance_half_tolerance_mm=.1,phase_samples=8,
            initial_mesh_phase_rad=0.0)
        self.assertEqual(result["status"],"REJECT_SAMPLED_COLLISION")


    def test_all_four_c01_meshes_have_min_nominal_max_sweeps(self):
        mesh_specs=[
            ("MESH-10-60-A",10,60,2.800),
            ("MESH-12-60",12,60,2.880),
            ("MESH-10-40",10,40,2.000),
            ("MESH-10-60-B",10,60,2.800),
        ]
        for mesh_id,za,zb,center in mesh_specs:
            with self.subTest(mesh=mesh_id):
                a=closed_involute_gear_profile(module_mm=.08,teeth=za,
                    pressure_angle_deg=20,flank_samples=4,tip_arc_samples=2,root_arc_samples=3)
                b=closed_involute_gear_profile(module_mm=.08,teeth=zb,
                    pressure_angle_deg=20,flank_samples=4,tip_arc_samples=2,root_arc_samples=3)
                result=phase_resolved_mesh_sweep(profile_a=a["closed_xy_mm"],
                    profile_b=b["closed_xy_mm"],teeth_a=za,teeth_b=zb,
                    nominal_center_distance_mm=center,
                    center_distance_half_tolerance_mm=.005,phase_samples=8)
                self.assertEqual(len(result["center_distance_cases"]),3)
                self.assertEqual([c["center_case"] for c in result["center_distance_cases"]],
                                 ["minimum","nominal","maximum"])
                self.assertTrue(all(c["phase_samples"]==8 for c in result["center_distance_cases"]))


if __name__ == "__main__":
    unittest.main()
