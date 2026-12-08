# WP-78 — C-01 Weekday/Date-Only Scope and CAD Handoff Reconciliation

**Document ID:** C01-WP-78  
**Revision:** 0.1  
**Status:** Design-authority scope decision implemented in active registers; physical geometry remains open  
**Program:** STEWARD C-01  
**Date:** 2026-12-08  
**Predecessors:** WP-07, WP-12, WP-20, WP-68, WP-73, WP-77, C-01 Requirements Rev 0.3

## 1. Decision

C-01 has **no month window and no month indication**. The month display, month-indexing mechanism, month corrector, and month-specific dial/CAD reservation are excluded from the C-01 baseline. Any future twelve-position month indication belongs to the separate LUNAR design.

C-01 retains:
- hours and minutes;
- continuous running seconds (desired);
- central chronograph seconds;
- 30-minute chronograph totalizer;
- 12-hour chronograph totalizer;
- seven-position weekday;
- 1–31 day-of-month.

The weekday/date calendar is conventional, not annual or perpetual. After a 28-, 29-, or 30-day month, the wearer manually corrects the date. Weekday continues its daily progression; date correction must not change weekday state.

## 2. Authoritative calendar behavior

The functional calendar contract is weekday/date only:

| Function | C-01 behavior | Status |
|---|---|---|
| Weekday | Seven indexed states; one advance per calendar day | Required |
| Date | Thirty-one indexed positions, 1–31 | Required |
| Daily drive | Calendar take-off and indexing sequence to be designed and verified | Open |
| Date correction | Correct date independently without changing weekday | Required interface behavior; mechanism open |
| Weekday correction | Correct weekday independently without changing date | Required interface behavior; mechanism open |
| Shorter-month handling | Manual date correction after 28/29/30-day months | User procedure |
| Month indication | No window, display, indexer, or corrector | Excluded |
| Annual/perpetual program | Not part of C-01 | Excluded |

The software calendar models may accept a supplied month length to test shorter-month user procedures. That input is test context only; it does not represent a month sensor, month wheel, month display, month cam, or annual program in the movement.

## 3. Functional interface contract

The active executable C-01 integrated-layout graph currently contains only the two calendar indication edges below. Correction and dial-aperture contracts are required closure obligations, not claims that their physical interfaces are already modeled or selected:

| Interface | From → To | Required closure evidence |
|---|---|---|
| CAL-IF-01 | Calendar drive → weekday display | Seven-state indexing, detent retention, phase and cycle test |
| CAL-IF-02 | Calendar drive → date display | Thirty-one-position indexing, date wrap, detent retention and cycle test |
| CAL-IF-03 | Setting/correction control → weekday/date correction interfaces | Independent correction, safe mechanical state, interlock and misuse test |
| CAL-IF-04 | Calendar works → dial apertures | Controlled weekday/date display envelope, legibility, clearance and service access |

The exact drive take-off, gear ratios, indexing geometry, correction directions, control axes, safe-setting state, jumper forces, and calendar energy remain open. They must be established from controlled source data and tested geometry, not inferred from a generic caliber.

No month-related functional edge is permitted in the active C-01 register.

## 4. CAD and dial-side handoff

The active executable handoff is `tools/c01_integrated_layout.py`, with regression coverage in `tools/test_c01_integrated_layout.py`.

WP-78 requires:
- no `month_indexing`, `month_display`, or `month_corrector` component IDs;
- no month-related functional interfaces;
- display inventory DISP-01 through DISP-07 only;
- D/E/F common-envelope concepts contain weekday/date only;
- no reserved month window, month disc/ring, month corrector axis, or month swept envelope;
- no physical coordinates or dimensions promoted without source evidence.

The normalized dial studies in `tools/c01_dial_layout.py` and `tools/c01_mechanical_layout.py` already reserve weekday/date only; their coordinates remain concept placeholders, not physical dimensions. WP-74's P0 core register contains no calendar geometry and remains unchanged.

WP-68 Rev 0.6 is retained as historical concept material. Its month-related display reservations, calendar overlays, correction interfaces, comparison criteria, and month geometry assumptions are superseded and must not be used as C-01 CAD inputs.

## 5. Legacy month research retained, not integrated

The legacy `tools/c01_month_indication.py` model and its tests are retained for traceability and future LUNAR research. The module is explicitly labeled as not part of C-01. It is not an active C-01 requirement, interface, CAD source, or geometry authority. No source files are deleted.

Earlier month-related material in WP-13/WP-14 and WP-68 is not silently erased; its C-01 applicability is superseded by this decision. Any transfer into LUNAR requires a separate controlled LUNAR work package and review.

## 6. Controlled source updates

- C-01 Requirements Rev 0.3: month function requirements removed; weekday/date only baseline stated.
- WP-12 Rev 0.3: calendar scope corrected to weekday/date only; month indication explicitly excluded.
- WP-20 Rev 0.7: active functional baseline and integrated layout corrected; prior month extensions marked superseded.
- WP-68 Rev 0.6: marked historical for month-specific content; WP-78 supersedes those CAD assumptions.
- WP-73 Rev 0.2: P1 calendar integration corrected to weekday/date only.
- WP-77 Rev 0.2: design-authority month exclusion decision remains the governing scope record.

## 7. Verification and release boundary

Acceptance requires:
1. Integrated-layout regression tests confirm weekday/date components and interfaces resolve.
2. Tests reject month component IDs and month-related interface edges in the active C-01 model.
3. Display inventory contains exactly DISP-01 through DISP-07.
4. D/E/F candidate zones contain weekday/date roles and no month role.
5. Weekday/date logical tests retain independent correction, seven-state weekday progression, 31-position date progression, and shorter-month manual-correction behavior.
6. CAD output contains no month window or month mechanism reservation.
7. All physical dimensions, coordinates, gear ratios, calendar torque, correction forces, and axial stack values remain TBD until evidence is approved.

WP-78 authorizes scope reconciliation only. It does not select a dial candidate, freeze calendar architecture, approve physical geometry, authorize procurement/fabrication, merge a pull request, or deploy software.

**Success criterion:** the active C-01 requirement, weekday/date model, integrated functional graph, dial-side concept handoff, and prototype plan all agree that C-01 has weekday/date only and no month window.
