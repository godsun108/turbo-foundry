# STEWARD — P5 Day-of-Year / Ordinal Calendar Study

**Document ID:** C01M-WP-10  
**Revision:** 0.1  
**Status:** Exploratory complication study; no mechanism selected  
**Date:** 2026-12-08  
**Applies to:** STEWARD calendar design family; independent of C-01 base scope

## 1. Purpose

Record the design idea of displaying the ordinal day of the year: a number from 1 through 365 in a common year, or 1 through 366 in a leap year. This is a separate calendar indication from weekday, date, and month.

The concept is named **P5 — Day of the Year**. It is not part of C-01, and it is not automatically included in C-01M. It may later be explored as an optional companion complication or a distinct calendar derivative.

## 2. Display concepts

The companion SVG records three display directions:

- **P5-A — Numeric aperture:** direct three-digit display, such as `342`. Strongest immediate numeric reading; requires a three-digit display and appropriate carry/setting logic.
- **P5-B — Peripheral pointer:** pointer travels around an annual scale. Offers a visual sense of progression; scale density, reading precision, and annual reset must be evaluated.
- **P5-C — Ordinal subdial:** dedicated small register displays the day number. Visually distinct, but may compete with chronograph registers and other calendar indications.

The number 342 is illustrative only.

## 3. Leap-year problem and policy choices

A common year has 365 days. A leap year has 366. The ordinal number changes after February 28:

| Calendar date | Common year | Leap year |
|---|---:|---:|
| February 28 | 59 | 59 |
| February 29 | Not present | 60 |
| March 1 | 60 | 61 |
| December 31 | 365 | 366 |

Three mechanism/operation directions are retained for investigation:

### L1 — 365-position annual indication with leap-day exception

The normal indication runs 1–365. In a leap year, February 29 needs a defined behavior: for example, a special leap-day indication or a one-day exception followed by resynchronization. The exact display and correction sequence must be specified before design.

### L2 — 366-position annual indication

Provide 366 positions. In common years, one position is unused or skipped. This avoids forcing February 29 into an exception state but may complicate the scale, drive, and reading.

### L3 — Wearer-corrected ordinal indication

The wearer corrects the ordinal display when needed, using a clearly documented setting procedure. This may reduce calendar-programming complexity but introduces user burden and synchronization risk.

No direction is selected.

## 4. Calendar logic boundary

If the watch is intended to determine leap years automatically under the Gregorian calendar, the program must account for the century rule: years divisible by 4 are leap years, except century years not divisible by 400. A simple four-year cycle is therefore not a complete Gregorian perpetual-calendar rule.

The intended year range, leap-year source of truth, year indication or setting method, and behavior after power loss/stoppage must be defined. A watch without a year indication may require the wearer to set or confirm leap-year state manually.

## 5. Mechanical questions

Before choosing a mechanism:
- determine whether the ordinal indication advances daily from an existing calendar drive or needs a separate train;
- assess the 365/366-step annual program and year reset;
- define correction direction, range, safeguards, and synchronization procedure;
- evaluate whether February 29 is automatic, manually selected, or represented by a special state;
- measure added friction, drive torque, amplitude/rate effects, reserve, and interaction with chronograph operation;
- assess dial aperture/subdial packaging, carrier depth, hand stack, service access, and adjustment tools;
- ensure the ordinal display cannot silently drift from the weekday/date/month indications.

No torque, dimensions, gear ratios, cam profiles, materials, or tolerances are assumed.

## 6. Relationship to existing STEWARD work

- **C-01:** remains weekday/date-only. P5 is not added to C-01.
- **C-01M:** remains the separate month-window variant. P5 is not automatically part of C-01M.
- **P1–P4:** remain calendar presentation concepts for C-01M.
- **P5:** is a separate ordinal-calendar concept that may be combined with a future calendar derivative only after space, mechanism, energy, and usability reviews.

## 7. Current disposition

P5 is accepted as a design-board idea for further exploration. No leap-year policy, display type, mechanism, movement architecture, or product configuration is selected.

No CAD, procurement, fabrication, merge, or deployment is authorized.

**Next gate:** compare the three display styles against the STEWARD dial family and define the wearer-facing leap-day behavior before any mechanism architecture is proposed.
