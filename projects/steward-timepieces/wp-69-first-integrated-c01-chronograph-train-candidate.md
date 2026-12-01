# WP-69 — First Integrated C-01 Chronograph Train Candidate

- **Document ID:** SEB-C01-WP-69
- **Revision:** 0.1
- **Status:** Illustrative kinematic candidate; not a selected or released design
- **Executable model:** `tools/c01_chrono_train_candidate.py`
- **Candidate data:** `data/c01-chrono-train-candidate-001.json`
- **Verification:** `tools/test_c01_chrono_train_candidate.py`

## 1. Purpose

Move from general chronograph architecture discussion to one explicit, testable train-ratio candidate for C-01. This candidate closes the required central seconds, 30-minute and 12-hour continuous-indication ratios using integer tooth counts and traceable arbor relationships.

It is a kinematic starting point only. It does not select the source arbor, counter convention, clutch, control system, gear module, pressure angle, center distances, physical layout, materials or manufacturing process.

## 2. Explicit candidate assumptions

- Source arbor speed: **1 rpm**, entered solely as a placeholder to close the ratios. It is not a measured or approved fourth-wheel speed.
- Central chronograph seconds: direct 1:1 drive from the assumed source through an as-yet-unselected coupling.
- Minute register: continuous 30-minute revolution, driven downstream of the engaged chronograph coupling from the central chronograph seconds arbor. This ensures it is stopped/held with the chronograph rather than running continuously from the going train.
- Hour register: continuous 12-hour revolution.
- All listed meshes are external spur-gear kinematic relationships.
- Compound pinions are rigidly assigned to the same arbor as their companion wheels.

These assumptions are deliberately visible in the JSON input. Changing source RPM requires recalculating all branch ratios; changing either counter to jumping indication invalidates the continuous-rotation branch schedule.

## 3. Candidate train schedule

| Branch | Stage | Driver | Driven | Ratio magnitude |
|---|---:|---:|---:|---:|
| Central seconds | Direct coupling | — | — | 1 |
| 30-minute register | 1 | 10T on chrono-seconds arbor | 60T | 1/6 |
| 30-minute register | 2 | 12T | 60T | 1/5 |
| 12-hour register | 1 | 10T | 40T | 1/4 |
| 12-hour register | 2 | 10T | 60T | 1/6 |

Therefore:

- Central seconds: (1\times1=1\) rpm (one revolution per 60 seconds).
- Minute register: (1\times\frac{10}{60}\times\frac{12}{60}=\frac{1}{30}\) rpm (one revolution per 30 minutes).
- Hour register: \(\frac{1}{30}\times\frac{10}{40}\times\frac{10}{60}=\frac{1}{720}\) rpm (one revolution per 12 hours).

Each two-mesh counter branch returns to the same rotational direction as its input. The minute branch is driven from the central chronograph seconds arbor, downstream of the clutch; the hour branch is driven from the minute-register arbor. This keeps both totalizers within the chronograph's coupled elapsed-time train.

## 4. What is now actually closed

The executable model uses exact rational arithmetic and verifies:
- every gear ID is unique;
- every gear has one arbor assignment and an integer tooth count;
- every stage references existing gears;
- successive stages connect through the correct compound arbor;
- branch output arbor identity is consistent;
- exact output speed matches the stated period;
- direction and stage count are reported.

The synthetic tests exercise exact 1 rpm, 1/30 rpm and 1/720 rpm closure, disconnected-path rejection, duplicate gear rejection and target mismatch detection.

## 5. What remains open before geometry

The minute and hour counters are downstream of the central chronograph seconds arbor/coupling in this candidate, so they stop and resume with the elapsed-time train. The tooth schedule is not yet a gear design. The next engineering pass must establish:

1. approved source arbor identity and measured RPM under defined conditions;
2. counter display convention (continuous versus jumping) for each register;
3. module, pressure angle, tooth system and minimum pinion tooth policy;
4. profile shift, addendum/dedendum, undercut and contact ratio;
5. center distances and XY arbor coordinates;
6. axial layers, arbor lengths, pivots, jewels and bridge supports;
7. torque capacity, tooth strength, friction, efficiency and wear;
8. register hand inertia, reset-heart interfaces and zeroing loads;
9. actual square-package clearance and service access.

The 10T pinions are arithmetic candidates only. They must not be presumed acceptable; undercut, contact, strength and manufacturability checks may require different counts or a different topology.

## 6. Decision boundary

This is one candidate for analysis, not an architecture winner. No C-01 movement architecture, clutch, control mechanism, counter mode, gear geometry or physical fit is approved. The model reports all physical and manufacturing release flags as false.

**Next:** run the candidate through WP-38/WP-39 tooth geometry and optimization, then hand only evidence-backed candidate coordinates into WP-40/WP-23 layout and WP-37 detailed arbor engineering.
