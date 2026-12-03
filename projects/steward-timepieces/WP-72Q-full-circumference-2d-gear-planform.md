# WP-72Q — Full-Circumference 2-D Gear-Planform Screen

Status: implemented; CI evaluation pending.

## Objective

WP-72P's interval bound remained unresolved at its 768-phase cap. WP-72Q advances the geometry scope instead of simply increasing the phase count: it screens the complete tooth circumference of both wheels and each wheel's root disk against the opposing teeth.

## Geometry represented

- Every rack-generated, backlash-adjusted tooth polygon on both gears (10+60, 12+60, or 10+40).
- Each gear's root disk as an exact circle in the 2-D plane.
- All cross-wheel tooth-polygon pairs at each sampled phase.
- Every tooth against the opposing gear's root disk.
- Root-disk-to-root-disk clearance.

Circle-to-polygon clearance is computed from the exact circle radius and the polygon's straight segments. Tooth-to-tooth collision uses the existing polygon intersection and distance predicates. Disjoint axis-aligned bounding boxes provide conservative lower bounds before narrow-phase polygon checks.

## Scope and limitations

WP-72Q evaluates 49 poses over one pinion tooth pitch when configured for 48 phase samples. It includes the full radial tooth circumference and root disks, unlike WP-72P's three-tooth local mesh patch.

This is still a sampled 2-D planform screen. It does not prove collision-free motion between phase samples. The root disk represents the wheel's 2-D material up to its root circle; it is not a detailed hub, spoke, skeletonized web, arbor hole, or axial model. The tooth profiles remain sampled rack-envelope polygons, not exact analytic CAD solids.

No result establishes axial clearance, face-width overlap, hub interference, bearing/arbor deflection, runout, production tolerance stack, contact stress, lubrication, wear, or manufacturing acceptance.

No CAD dependency is installed. No design is selected or frozen; no manufacturing drawing or release is authorized.
