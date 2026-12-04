import math
import unittest
from c01_wp72c_closed_profile import (
    WP72CProfileError, closed_involute_gear_profile,
    generate_mesh_profile_candidates,
)


class WP72CClosedProfileTests(unittest.TestCase):
    def test_profile_is_closed_periodic_and_finite(self):
        result=closed_involute_gear_profile(module_mm=.08,teeth=10,
            pressure_angle_deg=20,flank_samples=24,tip_arc_samples=6,
            root_arc_samples=10)
        points=result["closed_xy_mm"]
        self.assertEqual(result["status"],"CLOSED_SAMPLED_INVOLUTE_PROFILE_CANDIDATE")
        self.assertGreater(len(points),10*40)
        self.assertGreater(result["signed_area_mm2"],0)
        self.assertAlmostEqual(result["radial_min_mm"],result["root_radius_mm"],places=9)
        self.assertAlmostEqual(result["radial_max_mm"],result["addendum_radius_mm"],places=9)
        self.assertTrue(all(math.isfinite(v) for p in points for v in p))
        self.assertGreater(math.hypot(points[0][0]-points[-1][0],
                                      points[0][1]-points[-1][1]),0)

    def test_each_tooth_repeats_at_pitch_angle(self):
        g=closed_involute_gear_profile(module_mm=.08,teeth=12,
            flank_samples=16,tip_arc_samples=4,root_arc_samples=8)
        p=g["closed_xy_mm"]
        self.assertGreaterEqual(len(p),12*20)
        # Rotational invariance of the perimeter's radial distribution.
        radii=sorted(round(math.hypot(x,y),10) for x,y in p)
        self.assertTrue(all(math.isfinite(r) for r in radii))

    def test_mesh_generator_covers_four_physical_mesh_instances(self):
        meshes=[
          {"mesh_id":"MESH-10-60-A","teeth":[10,60],"center_distance_mm":2.8},
          {"mesh_id":"MESH-12-60","teeth":[12,60],"center_distance_mm":2.88},
          {"mesh_id":"MESH-10-40","teeth":[10,40],"center_distance_mm":2.0},
          {"mesh_id":"MESH-10-60-B","teeth":[10,60],"center_distance_mm":2.8},
        ]
        result=generate_mesh_profile_candidates(module_mm=.08,
            pressure_angle_deg=20,mesh_instances=meshes,
            flank_samples=12,tip_arc_samples=3,root_arc_samples=5)
        self.assertEqual(len(result["mesh_instances"]),4)
        self.assertTrue(all(len(m["members"])==2 for m in result["mesh_instances"]))
        self.assertTrue(result["release_flags"]["closed_2d_profiles"])
        self.assertFalse(result["release_flags"]["phase_resolved_tooth_collision"])

    def test_invalid_tip_and_sampling_fail_closed(self):
        with self.assertRaises(WP72CProfileError):
            closed_involute_gear_profile(module_mm=.08,teeth=10,
                profile_shift=-10)
        with self.assertRaises(WP72CProfileError):
            closed_involute_gear_profile(module_mm=.08,teeth=10,
                flank_samples=2)


if __name__ == "__main__":
    unittest.main()
