# C-01 Escape-Wheel Geometry Input Contract

- **Document ID:** SEB-C01-WP-SMEP-002
- **Revision:** 0.1
- **Status:** Parametric input contract and candidate geometry generator; no tooth profile approved
- **Software:** `tools/c01_escapement_wheel_geometry.py`
- **Verification:** `tools/test_c01_escapement_wheel_geometry.py`
- **Depends on:** WP-SQ-08, WP-SQ-09, WP-SQ-10, WP-22, WP-55

## 1. Purpose

Provide a controlled way to pattern a supplied, dimensioned escape-wheel tooth-sector profile around a wheel axis and generate a reviewable OpenSCAD candidate. This closes a software/geometry-interface gap without inventing tooth geometry.

## 2. Why no tooth form is generated yet

WP-SQ-09 has not selected the escapement architecture. WP-SQ-10 explicitly distinguishes lock, unlock, release, wheel advancement, impulse, drop, banking and safety actions. A generic gear tooth, involute spur tooth or arbitrary trapezoid is not an acceptable substitute for an escapement tooth.

Accordingly, the generator requires a complete one-pitch sector profile supplied as explicit XY coordinates with source revision, evidence ID, configuration revision and profile-definition label. The generator does not infer a profile from tooth count, frequency, wheel diameter or a rendering.

## 3. Input contract

- Tooth count: positive integer supplied by the design input; not defaulted.
- Sector profile: simple, non-self-intersecting polygon in millimetres, represented relative to the wheel axis.
- Angular bounds: all profile vertices must lie within plus/minus half the angular pitch, and the profile must touch both sector boundaries.
- Bore diameter and axial thickness: positive, explicit inputs.
- Wheel centre: explicit XY coordinate (zero is permitted only when supplied).
- Provenance: component ID, configuration revision, source revision, evidence ID and profile-definition label are mandatory.

The sector is replicated at (360/N) degree increments. The central bore is subtracted and the profile is extruded by the supplied thickness.

## 4. Automated checks

The software checks numeric finiteness, positive dimensions, integer tooth count, unique vertices, non-zero polygon area, polygon self-intersection, sector angular bounds, sector boundary coverage and profile-to-bore radial separation.

## 5. Limitations

This generator does not determine or verify tooth curvature, locking face, impulse face, drop, draw, pallet compatibility, escape-wheel runout, material, surface treatment, tolerances, contact stress, friction, wear, shock behavior, balance interaction or manufacturability. Polygon replication is a geometric CAD operation only.

## 6. Acceptance and next gate

- Unit tests pass for synthetic fixtures and invalid-input rejection.
- A C-01 profile may not be populated until the selected architecture, event convention, tooth count, source geometry, units, datum and inspection basis are reviewed and approved.
- The resulting solid remains a candidate until independent geometry, contact, tolerance, process and physical-prototype verification are complete.
