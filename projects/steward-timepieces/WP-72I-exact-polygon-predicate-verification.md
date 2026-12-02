# WP-72I — Exact-Predicate Polygon Verification

- **Document ID:** SEB-C01-WP-72I
- **Status:** independent sampled-polygon predicate verification; provisional
- **Predecessors:** WP-72G shifted rack generation; WP-72H sampled swept mesh
- **Kernel:** `tools/c01_wp72i_exact_polygon.py`
- **Tests:** `tools/test_c01_wp72i_exact_polygon.py`
- **Receipt:** `tools/report_c01_wp72i.py`

## 1. Purpose

WP-72I adds an independent geometric-predicate implementation to cross-check the sampled WP-72G tooth polygons used by WP-72H. It uses exact rational arithmetic for orientation, segment intersection, point-on-segment, and point-in-polygon predicates.

Each incoming binary floating-point coordinate is converted to its exact rational representation. The predicates therefore avoid scale-dependent geometric epsilons and ambiguous near-collinear orientation decisions for the represented polygon vertices.

## 2. Scope

The kernel classifies two simple polygonal boundaries as disjoint, boundary-contacting/crossing, or containment. Boundary contact is conservatively treated as intersection.

The report applies this independent kernel to the four C-01 mesh instances at a declared finite set of equally spaced phases. It uses the same generated polygon vertices and kinematic transforms as the WP-72H candidate, but an independent exact-predicate relation test.

## 3. Acceptance and interpretation

A result is a predicate-verification receipt for the sampled polygon coordinates only. It can reveal disagreement with the WP-72H floating-point/tolerance-based relation routine and can identify sampled boundary contact or overlap at checked phases.

It does not certify:
- exact analytic involute or rack-envelope geometry;
- exact CAD-kernel Boolean operations on curved geometry;
- continuous-phase clearance between samples;
- 3-D tooth face, shaft, bearing, bridge, or plate interference;
- backlash, contact ratio under load, stress, fatigue, wear, lubrication, or efficiency;
- production tolerances or manufacturing release.

The 24-interval default is a diagnostic spot-check, not a continuous proof. WP-72H's tolerance rejection remains authoritative until the candidate geometry and tolerance basis are revised and independently verified.

## 4. Required next gate

After reviewing the WP-72I receipt, the next CAD-kernel work package must establish a supported, reproducible OpenCASCADE/FreeCAD or equivalent exact-curve workflow on the project's self-hosted runner. Dependency availability and version pinning must be confirmed before the CAD kernel is made a mandatory CI dependency.

**No gear pair is selected or released by WP-72I.**
