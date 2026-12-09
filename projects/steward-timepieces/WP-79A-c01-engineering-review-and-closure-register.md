# WP-79A — C-01 Weekday/Date Engineering Review and Closure Register

**Document ID:** C01-WP-79A  
**Revision:** 0.1  
**Status:** Engineering review; findings open  
**Program:** STEWARD C-01  
**Reviewed baseline:** WP-79 Rev 0.1, reference model and WP-79 regression tests at `8dc129fbdf0c9a5f0ca2ddabf679a1a0d5083698`  
**Scope authority:** WP-78; C-01 weekday/date only

## 1. Review disposition

WP-79 is acceptable as a preliminary functional state contract. Its two-state-variable model (weekday index 0–6 and date position 1–31), daily joint advance, independent correction invariants, and manual shorter-month procedure are coherent.

This review does **not** close the physical calendar design. No drive architecture, corrector transmission, jumper, spring, engagement phase, dimensions, loads, or safety mechanism is selected or validated.

C-01 remains explicitly month-free: no month window, month indication, month indexer, month corrector, annual program, or perpetual-calendar function.

## 2. Findings and required actions

### WP79A-F01 — Correction permission is a software precondition, not a safety mechanism

**Evidence:** `c01_calendar_model.py` accepts a boolean `correction_permitted`; the tests pass `True`. The model cannot inspect a physical mechanism or establish that the calendar is in a safe engagement phase. WP-79 correctly states that this boolean is only a test guard.

**Risk:** Callers may misread a successful model call as proof that a physical correction is safe.

**Action:** Keep the model explicitly software-only. In a future API cleanup, prefer a test-specific permission name and error wording that do not imply the boolean itself verifies hardware. The physical design must separately supply mechanism-derived phase analysis and a verified interlock or validated operating restriction. Do not invent a universal clock-time prohibition window.

**Disposition:** Open; documentation/API clarity. No physical safety claim.

### WP79A-F02 — Reconcile WP-10 month-end language with the 31-position mechanical rule

**Evidence:** WP-79 defines one identical daily event for every date position, including 31→1, regardless of real-world month length. After a 28-, 29-, or 30-day month, the wearer manually advances the date wheel by 3, 2, or 1 steps respectively. WP-10 §8 lists “month-end date transition and date rollover” among required calendar tests without explicitly distinguishing the natural 31-position wrap from the wearer's manual shorter-month correction.

**Risk:** A later implementation could accidentally reintroduce automatic month-length behavior or conflate two different operations.

**Action:** Clarify WP-10 test terminology:
- **Daily mechanical changeover:** date advances one position on the 31-position wheel; 31→1 is its natural wrap, with weekday advancing once.
- **Shorter-month user correction:** after the ordinary daily changeover, the wearer manually advances date only by 3/2/1 positions for 28/29/30-day months.
- Neither operation stores or senses month length in the C-01 mechanism.

**Disposition:** Open; cross-document wording clarification only.

### WP79A-F03 — Event overlap and sequencing are not yet specified

**Evidence:** WP-79 defines daily changeover and independent correction as separate state transitions but does not define what happens if a user correction is attempted during or near the daily indexing event.

**Risk:** A physical corrector could engage a partially indexed date/weekday element, causing a missed step, double step, jam, or damage.

**Action:** Before selecting control geometry, define the mechanical event phases and the allowed correction states. Establish whether correction is physically inhibited during engagement, or whether a validated operating restriction is used. Specify event precedence, recovery behavior after interrupted indexing, and tests for attempted correction during each hazardous phase. Do not choose a time-of-day window until the actual mechanism establishes it.

**Disposition:** Open; required before physical corrector design release.

### WP79A-F04 — Drive, indexing, retention, and correction interfaces remain unclosed

**Evidence:** WP-79 intentionally leaves drive take-off, shared/separate drive elements, finger geometry, jumper architecture, correction transmission, control allocation, and radial/axial packaging unresolved.

**Risk:** Assigning tooth counts or CAD coordinates before these interfaces are established would create unsupported geometry and could constrain later architecture choices.

**Action:** Maintain non-dimensional CAD placeholders only. Close the following interfaces from evidence:
1. daily drive source and cadence, reconciled with the going train;
2. weekday and date indexing method, including whether drive elements are shared;
3. jumper/detent retention and indexing completion;
4. independent corrector transmission and control allocation;
5. physical correction inhibit or validated restriction;
6. dial datum, indication orientation, character legibility, and clearances;
7. service access and assembly/phasing references.

**Disposition:** Open; no architecture selected.

### WP79A-F05 — Software regression coverage is not physical verification

**Evidence:** The WP-79 tests verify state arithmetic and correction invariants. They do not measure physical indexing, retention, peak forces, energy, engagement, wear, or timekeeping disturbance.

**Risk:** Passing software tests could be mistaken for proof of a working calendar mechanism.

**Action:** Preserve separate evidence classes:
- **Software:** state transitions, wrap, correction invariants, invalid inputs, and repeatable reference-model behavior.
- **Bench prototype:** measured step completion, missed/double-step rate, retention, correction force/torque, engagement safety, energy demand, and interference.
- **Integrated movement:** rate/amplitude disturbance, reserve-state sensitivity, chronograph interaction, and endurance/service repeatability.

**Disposition:** Open; software CI passed, physical evidence not yet available.

### WP79A-F06 — Expand reference-model regression before mechanism work

**Evidence:** Current WP-79 tests cover full weekday and date cycles independently, one joint 31→1 / 6→0 transition, correction direction and independence, shorter-month manual steps, permission rejection, and absence of month fields.

**Action:** Add software tests for:
- the complete 217-event combined weekday/date supercycle (LCM of 7 and 31);
- correction invariants across every weekday/date state and both directions;
- invalid state types and boundary values;
- repeated daily transitions across multiple supercycles.

These tests improve state-model confidence only; they do not prove physical repeatability or retention.

**Disposition:** Recommended software hardening; does not block the preliminary contract.

### WP79A-F07 — Keep calendar energy helper outputs in their proper evidence class

**Evidence:** WP-10 requires calendar load measurement across normal changeover, correction, low-reserve, and simultaneous chronograph cases. The existing `calendar_event_energy_per_day` helper only sums supplied energy values under a caller-declared coincidence convention.

**Risk:** A simple sum cannot establish peak torque, transient impulse, event duration, timekeeping disturbance, or measured calendar energy.

**Action:** Treat helper output as bookkeeping/calculation only. Physical closure requires time-resolved measurements at a declared boundary, separate steady and transient behavior, calibrated instrumentation, and matched operating conditions. Record whether weekday/date indexing events are coincident or sequential from actual mechanism evidence rather than assuming it.

**Disposition:** Open; no measured calendar load exists in this review.

## 3. Verification and release gates

| Gate | Required evidence | Current status |
|---|---|---|
| Functional state contract | 7 weekday states; 31 date positions; daily joint advance; independent correction | Software regression passed |
| Shorter-month procedure | Manual date-only 3/2/1 steps; no month state | Software regression passed |
| Drive architecture | Source, cadence, indexing and retention architecture | Open |
| Correction architecture | Independent controls, engagement, phase and safe-state behavior | Open |
| Dial interface | Controlled datums, aperture, orientation, legibility and clearances | Open |
| Energy and timing | Measured event loads and integrated rate/amplitude impact | Open |
| Prototype repeatability | Instrumented missed/double-step, retention, correction and endurance tests | Open |
| CAD release | Approved dimensions, tolerances, datums and interface evidence | Not authorized |

## 4. Recommended next engineering sequence

1. Clarify WP-10 §8 terminology so its calendar test cases cannot be read as an automatic month program.
2. Expand the software reference-model tests identified in WP79A-F06.
3. Create a non-dimensional calendar interface/phase diagram identifying required inputs and outputs without selecting a physical architecture.
4. Compare candidate drive/corrector arrangements only after the interface requirements and evidence criteria are agreed.
5. Do not release calendar geometry until drive, correction, retention, safety, energy, and packaging evidence is available.

## 5. Explicit exclusions and authority

This review does not authorize:
- any month indication or month-related mechanism in C-01;
- selection of a calendar architecture or correction window;
- gear tooth counts, dimensions, coordinates, spring rates, materials, or tolerances;
- dimensioned CAD, procurement, fabrication, or physical testing;
- PR merge or deployment.

**Final disposition:** WP-79 is a sound preliminary functional contract. The calendar mechanism is not yet designed or physically validated. The next work should close the cross-document wording and software coverage gaps, then proceed to evidence-led interface architecture—not guessed geometry.
