# WP-98 — C-01 Dynamic Barrel/Going-Train Interface Evidence

- **Document ID:** SEB-C01-WP-98
- **Revision:** 0.1
- **Status:** Software adapter implemented with synthetic tests; awaiting CI and review
- **Program:** STEWARD C-01
- **Branch:** steward/c01-wp79-calendar-drive-correction-contract-v1
- **Authority:** WP-28 for matched interface torque/speed comparisons
- **Predecessors:** WP-27, WP-28, WP-95, WP-96 and WP-97
- **Implementation:** tools/c01_dynamic_interface.py
- **Tests:** tools/test_c01_dynamic_interface.py
- **Runtime:** Python standard library plus existing project WP-28 module

## 1. Objective

Create a time-resolved evidence adapter for measured supplied and required torque/speed at one declared physical interface. Preserve the common timebase and reserve-state identity, delegate instantaneous comparison to WP-28, and calculate ideal shaft-energy integrals over the measured interval.

WP-98 does not replace WP-28, choose an escapement, select interface geometry, infer balance amplitude/rate, or establish reserve performance.

## 2. Required evidence package

Each dataset identifies campaign, movement revision, test-configuration revision and trial; interface ID and physical boundary ID; reserve-state ID and supplied reserve-state fraction; common timebase ID; immutable native raw-file name and SHA-256 digest; four distinct channel IDs and calibration record references; supplied torque (N·m) and speed (rad/s); required torque (N·m) and speed (rad/s); monotonically increasing sample index and timestamp in seconds on the common timebase; and an explicitly supplied speed-match tolerance with its approval reference.

All four channels must declare current calibration status. The adapter records calibration references but does not authenticate certificates or prove calibration adequacy.

## 3. Time alignment and validation

The native byte stream is hashed and compared with the dataset digest. Every sample contains the four measurements at one synchronized time coordinate. The adapter rejects missing channels, duplicate channel IDs, non-finite/negative torque, non-positive speed, duplicate or decreasing timestamps, and duplicate or decreasing sample indices.

The adapter assumes the data-acquisition system has already synchronized the four channels. A shared timebase identifier and common sample timestamps are required, but clock synchronization accuracy must be established by the measurement procedure and uncertainty budget.

## 4. WP-28 interface handoff

Every time sample is passed to the existing WP-28 evaluate_interface_power authority as a unique state record. The declared physical boundary and explicit speed-match tolerance are retained. WP-28 evaluates, at each sample, relative speed mismatch, supplied and required torque, supplied and required ideal shaft power, torque and power margins, and speed/torque/power pass-fail conditions.

A positive interval-integrated energy margin cannot erase a negative instantaneous torque or power margin. Both results are reported independently.

## 5. Time-integrated ideal shaft energy

For each sample, ideal shaft power is calculated from measured torque and angular speed:

P(t) = T(t) × ω(t)

Supplied and required power are separately integrated over the measured time interval using trapezoidal time integration. The result is a calculated ideal shaft-energy comparison at the named boundary, not energy delivered to the balance or a complete escapement-efficiency model.

No interpolation beyond the first or last measured sample is performed. No extrapolation to unmeasured reserve states is performed.

## 6. Acceptance and interpretation

The adapter reports the full WP-28 per-sample state evaluation; minimum instantaneous torque and ideal-power margins through WP-28; speed-match pass/fail at every sample; integrated supplied and required ideal shaft energy; interval energy margin; source digest and all test identity fields.

WP-98 does not create a project-level pass threshold. The speed tolerance must be approved outside the adapter and is only recorded, not authenticated. Engineering acceptance still requires approved limits, uncertainty analysis, repeatability, interface suitability and WP-28 amplitude/rate evidence.

A positive integrated energy margin does not prove adequate torque at every instant. A positive power margin does not prove impulse shape, escapement lock/release, low friction, amplitude or stable rate.

## 7. Synthetic acceptance tests

Tests cover native raw-byte digest verification; time-resolved supplied/required shaft-energy integration; detection of a negative instantaneous margin despite positive total interval energy margin; current calibration status; mandatory speed-tolerance approval reference; monotonic timestamps and sample indices; distinct channel identities; explicit interface boundary and minimum sample count; and explicit non-authorization of hardware tests and reserve claims.

All fixtures are synthetic and are not C-01 measurements.

## 8. Limitations and follow-on

No calibration certificates are independently verified. No sensor clock synchronization uncertainty is calculated. No torque-transducer or encoder mounting effects are modeled. No shaft compliance, backlash, friction, lubrication or transient impulse waveform is modeled. No balance amplitude, rate, beat error or event count is inferred. No reserve-duration or full-wind-to-end-of-run claim is established. WP-28 acceptance limits and escapement architecture remain unselected.

## 9. Release boundary

WP-98 is a software/data integration layer only. It authorizes no procurement, supplier contact, specimen acquisition, handling, spring winding/unwinding, powered test, fabrication, movement assembly, design freeze, merge or deployment.

**Disposition:** WP-98 creates a traceable time-series path into WP-28's existing interface comparison authority. Dynamic C-01 performance remains unproven until calibrated, synchronized, uncertainty-characterized measurements and approved engineering criteria exist.
