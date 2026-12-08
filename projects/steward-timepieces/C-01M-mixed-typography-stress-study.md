# C-01M — Mixed Abbreviation and Full-Name Typography Stress Study

**Document ID:** C01M-WP-06  
**Revision:** 0.1  
**Status:** First-pass text-content specification; no font, aperture, or physical scale selected  
**Date:** 2026-12-08  
**Applies to:** STEWARD C-01M only

## 1. Purpose

Define a mixed typography approach in which some calendar fields use compact abbreviations and others may use full names. The C-01M family should support both concise at-a-glance reading and richer, more expressive calendar presentation without forcing one universal text format.

This work package follows C01M-WP-05. It does not change the C-01 weekday/date-only scope.

## 2. User-directed design intent

The user wants to use **some abbreviations and some full names**. Therefore:
- abbreviated and full-name treatments are both valid design vocabulary;
- the three presentation families may use different combinations;
- no single text format is mandated across P1, P2, and P3;
- the selected combination must remain legible and visually balanced.

## 3. Controlled calendar vocabulary

### Weekday

| Full name | Compact form |
|---|---|
| MONDAY | MON |
| TUESDAY | TUE |
| WEDNESDAY | WED |
| THURSDAY | THU |
| FRIDAY | FRI |
| SATURDAY | SAT |
| SUNDAY | SUN |

### Month

| Full name | Compact form |
|---|---|
| JANUARY | JAN |
| FEBRUARY | FEB |
| MARCH | MAR |
| APRIL | APR |
| MAY | MAY |
| JUNE | JUN |
| JULY | JUL |
| AUGUST | AUG |
| SEPTEMBER | SEP |
| OCTOBER | OCT |
| NOVEMBER | NOV |
| DECEMBER | DEC |

Date remains numeric, with the normalized visual test set using 01–31. Whether the final date indication uses a leading zero is not selected by this study.

## 4. Presentation-family typography strategies

### P1 — Unified continuous window

P1 remains the signature at-a-glance direction: weekday, date, and month share one continuous window.

Candidate text treatments:
- **Compact baseline:** `MON · 08 · JAN`
- **Weekday expanded:** `MONDAY · 08 · JAN`
- **Month expanded:** `MON · 08 · SEPTEMBER`
- **Fully expanded stress case:** `WEDNESDAY · 28 · SEPTEMBER`

The compact baseline is the first comparison state, not a final typography decision. Expanded forms test whether a continuous band can accommodate occasional full names without sacrificing legibility or proportion.

### P2 — Segmented assembly

P2 uses three aligned fields, allowing each field to be evaluated independently:
- weekday field: abbreviated or full name;
- date field: numeric;
- month field: abbreviated or full name.

This presentation is the most straightforward place to test mixed combinations because the weekday and month fields can be assigned different widths. No field widths are specified until controlled dial geometry exists.

### P3 — Distributed indications

P3 separates weekday, date, and month across the upper dial. It can explore the most expressive use of full names:
- weekday may appear as MONDAY or a compact form;
- date remains numeric;
- month may appear as SEPTEMBER or a compact form.

P3 remains an artistic/jewelry-oriented visual exploration. Text placement does not establish mechanical compatibility or common-movement feasibility.

## 5. Required text stress matrix

The typography review must include:
1. Every weekday in compact and full-name form.
2. Every date from 01 through 31.
3. Every month in compact and full-name form.
4. Mixed combinations, including:
   - `MON · 08 · JAN`
   - `WEDNESDAY · 08 · JAN`
   - `MON · 08 · SEPTEMBER`
   - `WEDNESDAY · 28 · SEPTEMBER`
   - `THURSDAY · 30 · NOVEMBER`
5. Visual comparison of abbreviations with full names for character balance, spacing, and ease of recognition.

The examples are test strings only, not approved dial copy or a calendar mechanism specification.

## 6. First-pass design guidance

- Keep the date visually distinct from the text fields.
- Prefer compact weekday and month forms when the unified band needs a stable, calm rhythm.
- Allow full names where a separate field or distributed layout gives the text room.
- Do not compress, condense, or reduce type size merely to force a long name into an unverified space.
- Preserve clear separators in P1 so the three information types remain immediately distinguishable.
- Review all weekday/month combinations, not only the illustrative examples.

These are design hypotheses for comparison, not measured legibility results.

## 7. Measurement and evidence boundary

No typeface, font weight, point size, tracking, aperture width, dial opening, physical scale, viewing distance, or lighting condition is currently controlled by this work package. Consequently:
- no measured text-width claims are made;
- no physical fit or wrist-distance legibility claim is made;
- SVG presentation coordinates must not be interpreted as millimetres or manufacturing dimensions;
- actual-scale testing remains blocked until controlled dial dimensions and a candidate typeface are supplied.

A later test record should identify the typeface/version, font size, tracking, rendered scale, print method, viewing distance, lighting, and reviewer observations.

## 8. Current disposition

- Mixed abbreviated and full-name typography is an explicit C-01M design requirement.
- P1 uses the compact unified treatment as its baseline, with expanded forms as stress cases.
- P2 is the natural candidate for independently sized abbreviated/full-name fields.
- P3 remains free to explore full-name, jewelry-oriented expression.
- No font, physical aperture, typography size, or final presentation has been selected.
- C-01 remains weekday/date-only and unchanged.

**Next gate:** choose candidate typefaces and obtain controlled dial-opening dimensions; then render the full text matrix at actual scale for comparative legibility review.
