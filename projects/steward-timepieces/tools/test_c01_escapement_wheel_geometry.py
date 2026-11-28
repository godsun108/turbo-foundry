import unittest
from c01_escapement_wheel_geometry import (
    generate_openscad, sample_sector_fixture, validate_wheel_input
)


class EscapeWheelGeometryTests(unittest.TestCase):
    def test_synthetic_sector_validates(self):
        result=validate_wheel_input(sample_sector_fixture())
        self.assertEqual(result["tooth_count"],12)
        self.assertEqual(result["profile_vertex_count"],4)
        self.assertFalse(result["physical_validation"])

    def test_generates_parametric_openscad(self):
        source=generate_openscad(sample_sector_fixture())
        self.assertIn("tooth_count = 12;",source)
        self.assertIn("linear_extrude(height=0.200000000)",source)
        self.assertIn("cylinder(h=0.220000000, d=bore_diameter)",source)

    def test_missing_provenance_rejected(self):
        data=sample_sector_fixture()
        data["evidence_id"]=""
        with self.assertRaisesRegex(ValueError,"evidence_id is required"):
            validate_wheel_input(data)

    def test_sector_outside_pitch_rejected(self):
        data=sample_sector_fixture()
        data["sector_profile_xy_mm"]=[[2,-20],[3,-20],[3,20],[2,20]]
        with self.assertRaisesRegex(ValueError,"half the angular tooth pitch"):
            validate_wheel_input(data)

    def test_missing_sector_boundary_rejected(self):
        data=sample_sector_fixture()
        data["sector_profile_xy_mm"]=[[2,-10],[3,-10],[3,10],[2,10]]
        with self.assertRaisesRegex(ValueError,"both +/- half-pitch"):
            validate_wheel_input(data)

    def test_bore_intersection_rejected(self):
        data=sample_sector_fixture()
        data["bore_diameter_mm"]=5.0
        with self.assertRaisesRegex(ValueError,"central bore"):
            validate_wheel_input(data)

    def test_self_intersection_rejected(self):
        data=sample_sector_fixture()
        data["sector_profile_xy_mm"]=[[2,-15],[3,15],[3,-15],[2,15]]
        with self.assertRaisesRegex(ValueError,"self-intersecting"):
            validate_wheel_input(data)

    def test_invalid_tooth_count_rejected(self):
        data=sample_sector_fixture()
        data["tooth_count"]=0
        with self.assertRaisesRegex(ValueError,"positive integer"):
            validate_wheel_input(data)


if __name__=="__main__":
    unittest.main()
