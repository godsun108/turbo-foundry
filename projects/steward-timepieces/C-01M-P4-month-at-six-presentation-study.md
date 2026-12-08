# C-01M — P4 Month-at-Six Presentation Study

**Document ID:** C01M-WP-09  
**Revision:** 0.1  
**Status:** Exploratory concept; not selected  
**Date:** 2026-12-08  
**Applies to:** STEWARD C-01M only

## 1. Concept

P4 adds a dedicated month aperture centered beneath the 12-hour chronograph totalizer at six o'clock. Weekday and date remain together in an upper display. The month is no longer part of the upper calendar band; it receives a separate lower-dial position.

This is a fourth C-01M presentation family. It does not modify C-01, WP-78, or WP-79.

## 2. Register-layout consequence

The current illustrative C-01M dial study places a chronograph totalizer at six o'clock. Simply adding a month window beneath that register would compete with the register, crowd the dial edge, and risk compromising legibility.

The P4 concept board therefore explores a different register arrangement:
- running seconds at the upper-left;
- 30-minute chronograph totalizer at the upper-right;
- 12-hour chronograph totalizer at lower center;
- dedicated month aperture directly below the 12-hour totalizer;
- weekday/date combined in an upper display.

This is an exploratory dial composition only. It does not establish that the current movement plate, train, hand stack, or calendar module can support the rearranged registers.

## 3. Typography specimen

The companion SVG compares EB Garamond, Inter, and IBM Plex Sans with the same calendar text:
- upper: `WEDNESDAY · 28`;
- lower month: `SEPTEMBER`.

The fonts are requested by SVG family name but are not embedded. Rendering may substitute fallback fonts. No typeface is selected.

## 4. Engineering questions

Before any movement or CAD work:
1. Establish whether the revised register positions are mechanically possible without changing the chrono train architecture.
2. Check register hand lengths, counter scales, totalizer visibility, and hand-sweep intersections.
3. Define the month display carrier/disc envelope and its drive/correction path.
4. Check vertical and radial clearance between the 12-hour register, month aperture, dial edge, and case.
5. Test abbreviated JAN–DEC and full month names, especially SEPTEMBER.
6. Review dial-side stack, bridge/plate packaging, crown/pusher/corrector axes, assembly tooling, and service access.
7. Measure correction force, retention, parasitic drag, amplitude/rate, reserve, and chronograph-running interaction.

If the arrangement requires incompatible movement changes, classify P4 as a derivative movement architecture rather than forcing it into the common C-01M platform.

## 5. Disposition

- P4 is retained as an additional presentation concept for comparison.
- P1 remains the preferred signature presentation unless the user chooses otherwise.
- P2 and P3 remain valid alternatives.
- No register position, aperture coordinate, dimension, typography size, gear train, or mechanism is approved.
- No CAD, procurement, fabrication, merge, or deployment is authorized.
- C-01 remains weekday/date-only and unchanged.

**Next gate:** compare P4's visual hierarchy against P1/P2/P3, then conduct a measured packaging and serviceability review with controlled movement and case envelopes.
