import unittest
from c01_wp71_geometry import GeometryError, gear, involute_flank, mesh_screen, candidate_coordinates


class WP71GeometryTests(unittest.TestCase):
    def make(self, z, x=0.45):
        return gear(module_mm=0.08, teeth=z, pressure_angle_deg=20,
                    profile_shift=x, evidence_id="SYNTHETIC", source_revision="TEST")

    def test_three_wp70_meshes_have_positive_contact_ratio(self):
        for z1,z2 in ((10,60),(12,60),(10,40)):
            result=mesh_screen(self.make(z1),self.make(z2))
            self.assertGreater(result["transverse_contact_ratio"],1.0)
            self.assertEqual(result["rack_generation_status"],"NOT_PERFORMED")

    def test_involute_flank_is_bounded_and_has_requested_samples(self):
        g=self.make(10)
        pts=involute_flank(g,17)
        self.assertEqual(len(pts),17)
        self.assertAlmostEqual((pts[0][0]**2+pts[0][1]**2)**0.5,g["base_radius_mm"])
        self.assertAlmostEqual((pts[-1][0]**2+pts[-1][1]**2)**0.5,g["addendum_radius_mm"])

    def test_tip_thickness_is_reported_and_positive_for_screen_candidate(self):
        for z in (10,12,40,60):
            self.assertGreater(self.make(z)["tip_thickness_mm"],0)

    def test_profile_shift_changes_tip_thickness(self):
        self.assertNotEqual(self.make(10,.2)["tip_thickness_mm"],self.make(10,.45)["tip_thickness_mm"])

    def test_candidate_coordinates_close_all_four_pair_distances(self):
        layout=candidate_coordinates()
        points={x["arbor_id"]:(x["x_mm"],x["y_mm"]) for x in layout["arbors"]}
        for mesh in layout["meshes"]:
            a,b=points[mesh["arbor_a"]],points[mesh["arbor_b"]]
            d=((a[0]-b[0])**2+(a[1]-b[1])**2)**0.5
            self.assertAlmostEqual(d,mesh["center_distance_mm"],places=8)

    def test_bad_inputs_fail_closed(self):
        with self.assertRaises(GeometryError):
            self.make(0)
        with self.assertRaises(GeometryError):
            gear(module_mm=.08,teeth=10,evidence_id="",source_revision="TEST")

    def test_incompatible_modules_rejected(self):
        a,b=self.make(10),self.make(60)
        b=dict(b); b["module_mm"]=.1
        with self.assertRaises(GeometryError):
            mesh_screen(a,b)


if __name__ == "__main__":
    unittest.main()
