"""Independent exact-predicate spot-check of WP-72G polygons at sampled poses.

This checks exact rational predicates on the floating-point polygon vertices
produced by WP-72G and transformed by WP-72H. It is not an exact CAD Boolean
on analytic involutes, a continuous-phase proof, or 3-D validation.
"""
import json
from math import pi

from c01_wp72g_shifted_rack import generate_shifted_tooth
from c01_wp72h_swept_mesh import _bounds, _box_gap, _contacting_tooth_polygons
from c01_wp72i_exact_polygon import polygon_relation_exact


MESHES = [
    {"mesh_id": "MESH-10-60-A", "teeth": (10, 60), "shifts": (0.55, -0.55), "center": 2.8},
    {"mesh_id": "MESH-12-60", "teeth": (12, 60), "shifts": (0.45, -0.45), "center": 2.88},
    {"mesh_id": "MESH-10-40", "teeth": (10, 40), "shifts": (0.55, -0.55), "center": 2.0},
    {"mesh_id": "MESH-10-60-B", "teeth": (10, 60), "shifts": (0.55, -0.55), "center": 2.8},
]


def run_report(phase_samples=24):
    results = []
    for mesh in MESHES:
        z1, z2 = mesh["teeth"]
        p1 = generate_shifted_tooth(teeth=z1, profile_shift=mesh["shifts"][0])
        p2 = generate_shifted_tooth(teeth=z2, profile_shift=mesh["shifts"][1])
        if p1["status"] != "SHIFTED_PROFILE_2D_SCREEN_PASS" or p2["status"] != "SHIFTED_PROFILE_2D_SCREEN_PASS":
            raise RuntimeError(f"{mesh['mesh_id']}: WP-72G profile generation rejected")
        contacts = []
        checked = 0
        for step in range(phase_samples + 1):
            phi = (2.0 * pi / z1) * step / phase_samples
            g1 = _contacting_tooth_polygons(p1["closed_xy_mm"], z1, phi, 0.0)
            g2 = _contacting_tooth_polygons(p2["closed_xy_mm"], z2,
                                             -phi * z1 / z2, mesh["center"])
            for i, a in enumerate(g1):
                for j, b in enumerate(g2):
                    if not _box_gap(_bounds(a), _bounds(b)) == 0.0:
                        # A zero box gap is necessary for any polygon contact;
                        # exact predicates then decide the candidate relation.
                        continue
                    checked += 1
                    relation = polygon_relation_exact(a, b)
                    if relation["intersects"]:
                        contacts.append({"phase_index": step, "pair": [i, j],
                                         "relation": relation["relation"]})
        results.append({
            "mesh_id": mesh["mesh_id"],
            "phase_samples": phase_samples,
            "polygon_pairs_checked": checked,
            "exact_predicate_contacts": contacts,
            "status": "CONTACTS_FOUND" if contacts else "NO_CONTACT_AT_CHECKED_PHASES",
        })
    return {
        "candidate_id": "C01-WP72I-EXACT-PREDICATE-SPOT-CHECK-001",
        "method": "exact_rational_predicates_on_sampled_float_polygon_vertices",
        "results": results,
        "limitations": [
            "not an exact Boolean on analytic involute or rack-envelope curves",
            "not a continuous-phase proof between checked samples",
            "not 3-D solid, contact stress, backlash, or production tolerance validation",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run_report(), indent=2, sort_keys=True))
