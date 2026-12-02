import unittest

from c01_wp72i_exact_polygon import WP72IError, polygon_relation_exact


class WP72IExactPolygonTests(unittest.TestCase):
    def test_disjoint_polygons(self):
        a = [(0, 0), (2, 0), (2, 2), (0, 2)]
        b = [(3, 0), (5, 0), (5, 2), (3, 2)]
        self.assertEqual(polygon_relation_exact(a, b)["relation"], "DISJOINT")

    def test_crossing_polygons(self):
        a = [(0, 0), (3, 0), (3, 2), (0, 2)]
        b = [(2, -1), (4, -1), (4, 1), (2, 1)]
        self.assertTrue(polygon_relation_exact(a, b)["intersects"])

    def test_containment_without_edge_crossing(self):
        outer = [(0, 0), (5, 0), (5, 5), (0, 5)]
        inner = [(1, 1), (2, 1), (2, 2), (1, 2)]
        self.assertEqual(polygon_relation_exact(inner, outer)["relation"],
                         "A_CONTAINED_IN_B")

    def test_boundary_touch_counts_as_intersection(self):
        a = [(0, 0), (1, 0), (1, 1), (0, 1)]
        b = [(1, 0), (2, 0), (2, 1), (1, 1)]
        self.assertEqual(polygon_relation_exact(a, b)["relation"],
                         "BOUNDARY_CONTACT_OR_CROSSING")

    def test_exact_predicate_resolves_near_collinear_binary_floats(self):
        # The third point is exactly above the represented binary line;
        # no scale-dependent epsilon is used to erase that distinction.
        a = [(0.0, 0.0), (1.0, 1.0), (2.0, 2.0)]
        with self.assertRaises(WP72IError):
            polygon_relation_exact(a, [(0, 0), (1, 0), (0, 1)])

    def test_rejects_non_finite_coordinate(self):
        with self.assertRaises(WP72IError):
            polygon_relation_exact([(0, 0), (1, 0), (0, float("nan"))],
                                   [(2, 2), (3, 2), (2, 3)])


if __name__ == "__main__":
    unittest.main()
