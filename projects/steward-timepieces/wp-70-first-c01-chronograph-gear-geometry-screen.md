# WP-70 — First C-01 Chronograph Gear Geometry Screening

- **Document ID:** SEB-C01-WP-70
- **Revision:** A — initial analytical candidate
- **Status:** Provisional geometry screen; no gear pair or module approved
- **Branch:** `steward/smep-001-integration-escapement-explorer-v1`
- **Predecessor:** WP-69 kinematic train candidate
- **Methods:** WP-38 involute screening; WP-39 pair optimization; WP-40 physical-layout handoff

## 1. Purpose

Move the WP-69 tooth schedule into a first dimensional gear-geometry screen. This work package evaluates the three unique external meshes in that schedule: 10:60, 12:60 and 10:40. It is a calculation candidate, not a selected gear system or manufacturing definition.

## 2. Explicit screening assumptions

The following values are introduced only to exercise the geometry model and must not be mistaken for approved C-01 requirements:

| Parameter | Screening value | Authority |
|---|---:|---|
| Module | 0.080 mm | Provisional sensitivity point |
| Reference pressure angle | 20° | Provisional conventional involute basis |
| Addendum coefficient | 1.00 | Provisional standard full-depth basis |
| Dedendum coefficient | 1.25 | Provisional standard full-depth basis |
| Pinion profile shift | +0.45 | Provisional undercut-mitigation candidate |
| Mating wheel profile shift | −0.45 | Balances shift sum to zero |
| Nominal center distance | m(z1+z2)/2 | Standard unshifted nominal reference only |

The 0.080 mm module is a dimensional scale example, not a design selection. A module sweep is required after the movement envelope, torque, material, tooth-system and supplier constraints are established.

## 3. First geometry results

| Mesh | Tooth counts | Nominal center distance | Calculated transverse contact ratio |
|---|---:|---:|---:|
| Chronograph seconds → minute intermediate | 10:60 | 2.800 mm | 1.4296 |
| Minute intermediate → 30-minute register | 12:60 | 2.880 mm | 1.4664 |
| Minute register → hour intermediate | 10:40 | 2.000 mm | 1.4162 |

These contact ratios use the stated provisional profile shifts and standard involute screening equations. They are analytical estimates only; no minimum acceptance threshold has been approved for this movement.

At this module, the 10-tooth pinion has pitch radius 0.400 mm, addendum radius 0.516 mm and root radius 0.336 mm under the stated +0.45 shift convention. The 12-tooth pinion has pitch radius 0.480 mm, addendum radius 0.596 mm and root radius 0.416 mm. These dimensions are sensitive to the assumed module and rack coefficients.

## 4. Critical engineering findings

1. **The 10-tooth pinions are the controlling risk.** A zero-shift, standard full-depth 20° rack screen flags potential undercut risk at this tooth count. Positive profile shift is a mitigation candidate, not proof that generated tooth geometry is free of undercut, interference or unacceptable tip/root form.
2. **Shift allocation changes the mating wheel.** Assigning +0.45 to a 10T pinion and −0.45 to its mating wheel preserves a zero shift sum in this simplified basis. It does not settle backlash, working pressure angle, cutter geometry, root fillet, tip thickness or tolerance.
3. **The 12T pinion also needs explicit review.** Its +0.45 shift is intentionally conservative for this first comparison; it may not be the optimum allocation.
4. **The 12-hour counter is driven from the 30-minute register arbor in WP-69.** This is a topology candidate only. Register convention, carry behavior, clutch isolation, backlash accumulation and reset behavior remain unresolved.
5. **Module cannot be selected from contact ratio alone.** Tooth strength, available radial/axial envelope, pivot diameter, wheel inertia, friction, manufacturing capability and service access remain unverified.

## 5. Required next engineering gates

- Run rack-generation/interference analysis for each pinion and mating wheel using a specified cutter/rack system.
- Check calculated tip thickness and root form; reject any sharp-tip or invalid-root geometry.
- Evaluate backlash and working center distance with explicit tolerance stack.
- Sweep module and profile-shift allocation against the actual plate/case envelope and torque budget.
- Reconcile the selected gear centers with WP-23 arbor coordinates and WP-40 axial layers.
- Measure or approve the actual chronograph source arbor speed before locking the tooth schedule.
- Verify dynamic load, efficiency, wear and timekeeping disturbance on a physical test bench.

## 6. Decision

**No gear geometry is selected.** The WP-69 integer schedule remains a kinematic candidate. WP-70 establishes a first, reproducible dimensional screen and exposes the 10T pinion as a high-priority design risk. All dimensions are provisional; physical fit, strength, power, manufacturing readiness and release remain false.
