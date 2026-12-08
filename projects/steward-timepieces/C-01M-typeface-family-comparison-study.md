# C-01M — Typeface Family Comparison and Typography Direction Study

**Document ID:** C01M-WP-07  
**Revision:** 0.1  
**Status:** Typeface shortlist and design-direction study; no typeface selected  
**Date:** 2026-12-08  
**Applies to:** STEWARD C-01M only

## 1. Purpose

Compare three distinct typographic directions for C-01M calendar indications before committing to a font, aperture, or physical layout. The study focuses on how each direction handles both abbreviated and full weekday/month names while keeping numeric dates immediately readable.

This is a design shortlist, not a claim that the named typefaces have been installed, rendered, licensed for production, or tested at actual dial scale.

## 2. Evaluation principles

A suitable C-01M calendar typeface should:
- make compact weekday and month abbreviations easy to distinguish;
- keep full names recognizable without excessive compression;
- render numerals 01–31 clearly, especially 1, 7, 8, and 0;
- provide balanced punctuation and separators for P1;
- work in separate fields for P2;
- allow more expressive placement for P3 without losing coherence;
- remain legible at the eventual physical aperture size.

The typography should not be forced into an aperture by shrinking it or using artificial horizontal compression.

## 3. Candidate directions

### A — Heritage / horological serif

**Candidate family:** EB Garamond

**Character:** Refined, literary, traditional, and jewelry-friendly. It can give full names such as SEPTEMBER or WEDNESDAY a distinctive, elegant character.

**Potential strengths:**
- expressive full-name calendar treatment;
- graceful contrast and traditional watchmaking associations;
- may distinguish C-01M from purely instrument-like digital calendar displays.

**Risks to test:**
- fine strokes may lose clarity at very small aperture sizes;
- compact uppercase abbreviations may need careful tracking;
- date numerals must be checked for shape and alignment, including numeral style and tabular support in the selected font build.

**Best initial exploration:** P3, and selective full-name treatments in P2. P1 should be stress-tested rather than assumed to fit.

### B — Contemporary / restrained sans

**Candidate family:** Inter

**Character:** Clean, neutral, highly legible, and contemporary. It is the baseline candidate for a balanced, modern STEWARD calendar.

**Potential strengths:**
- clear uppercase abbreviations;
- strong everyday readability;
- broad range of weights for subtle hierarchy;
- tabular numeral feature availability should be verified in the exact font build before use.

**Risks to test:**
- may feel generic unless letter spacing, weight, and separators are art-directed;
- full names in P1 may create a long continuous text run;
- the selected weight must retain clarity without appearing too heavy.

**Best initial exploration:** P1 compact baseline and P2 mixed abbreviated/full-name fields.

### C — Instrument / technical sans

**Candidate family:** IBM Plex Sans

**Character:** Engineered, precise, and instrument-like, with a distinct technical voice that suits a chronograph.

**Potential strengths:**
- purposeful technical character;
- clear distinctions between many letterforms;
- strong candidate for date numerals and compact calendar labels;
- family breadth allows hierarchy without mixing unrelated typefaces.

**Risks to test:**
- can make the dial feel more utilitarian than jewelry-oriented;
- heavier weights may visually dominate a narrow window;
- full names need testing for rhythm and width.

**Best initial exploration:** P1 and P2, with P3 as a technical-artistic contrast.

## 4. Controlled sample strings

Render the exact same strings in each candidate direction:

| Test | Calendar string | Primary question |
|---|---|---|
| Compact baseline | MON · 08 · JAN | Does the everyday display feel balanced? |
| Full weekday | WEDNESDAY · 08 · JAN | Does the weekday remain readable? |
| Full month | MON · 08 · SEPTEMBER | Does the month dominate the band? |
| Fully expanded | WEDNESDAY · 28 · SEPTEMBER | Does the longest combined text remain coherent? |
| Mixed long | THURSDAY · 30 · NOVEMBER | Are letterforms and numerals still distinct? |
| Numeral stress | 01 · 07 · 08 · 11 · 17 · 18 · 28 · 30 · 31 | Are similar and narrow numerals unambiguous? |

The full validation matrix must still cover all seven weekdays, all 31 date values, and all twelve months in both abbreviated and full-name forms.

## 5. Application by presentation

### P1 — Unified continuous window

Start with Inter and IBM Plex Sans for the compact signature display. Test EB Garamond as a deliberately more expressive direction. Compare compact, mixed, and fully expanded strings on the same baseline.

The preferred visual behavior is a calm single reading line: weekday, date, month. Separators should organize the information without looking like three separate frames.

### P2 — Segmented assembly

Test all three candidate families. Each field may use the same family with different content lengths. Avoid assuming that a full weekday and full month must both be used simultaneously; mixed combinations are a core part of the design.

### P3 — Distributed indications

Give EB Garamond a serious exploration here, including full weekday or month names. Compare against Inter and IBM Plex Sans to see whether a more expressive display can retain the same STEWARD identity.

## 6. Preliminary recommendation

Use **Inter as the neutral control**, **IBM Plex Sans as the technical control**, and **EB Garamond as the expressive heritage control**.

Do not select a winner yet. A strong product family may ultimately use:
- one consistent typeface across P1/P2/P3 with different weights and spacing; or
- a restrained pairing, such as a serif for a featured full-name field and a highly legible sans for the date.

A paired system should only be adopted if it improves hierarchy without making the dial feel like unrelated design languages.

## 7. Test protocol and constraints

For the next comparison:
1. Confirm exact font releases and license terms for the intended use.
2. Render identical strings in all three families, with matching nominal cap height and no horizontal scaling.
3. Compare regular and medium weights; test tracking as a controlled variable.
4. Verify tabular numeral behavior rather than assuming it from the family name.
5. Use the same neutral dial mock-up for P1, P2, and P3.
6. Once controlled dial-opening dimensions are available, render at actual scale and record print method, viewing distance, lighting, and reviewer observations.

No font metrics, physical text widths, aperture sizes, or wrist-distance legibility results are asserted in this study. Typeface availability and licensing must be checked against the exact files/releases before production use.

## 8. Current disposition

- **EB Garamond:** heritage / expressive candidate.
- **Inter:** neutral / contemporary control candidate.
- **IBM Plex Sans:** technical / instrument control candidate.
- No typeface or pairing is selected.
- P1 remains the preferred signature presentation; P2 and P3 remain valid family expressions.
- Mixed abbreviated and full-name calendar text remains a user-directed requirement.
- C-01 remains weekday/date-only and unchanged.

**Next gate:** produce same-template visual specimens for the three candidate families, then compare them at controlled actual scale once the dial envelope is known.
