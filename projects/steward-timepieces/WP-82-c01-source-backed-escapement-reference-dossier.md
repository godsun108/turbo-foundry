# STEWARD C-01 — WP-82 Source-Backed Escapement Reference Dossier

**Document ID:** C01-WP-82  
**Revision:** 0.1  
**Status:** Source review completed for reference implementations; no architecture selected  
**Predecessors:** WP-09, WP-25, WP-28, WP-80, WP-81, WP-SQ-09, WP-SQ-10, WP-SMEP-003  
**Scope:** Publicly documented mechanism behavior and service constraints; not a design-copy package

## 1. Purpose

WP-82 turns the open WP-80 comparison into a traceable reference dossier. It distinguishes:
- general architecture descriptions;
- exact reference-calibre evidence;
- manufacturer statements;
- peer-reviewed experimental findings;
- editorial/secondary descriptions;
- C-01-specific unknowns.

The dossier is intended to choose the next engineering reference to study, not to select or reproduce an escapement. The selected sources do not provide a complete dimensioned C-01-ready geometry or a common test dataset across all three families.

## 2. Controlled C-01 constraints

- Balance target: 4 complete cycles/s, 8 beats/s, 28,800 vph.
- Full-cycle target period: 0.250 s; half-cycle interval: 0.125 s.
- These are target-derived timing definitions, not measured oscillator performance.
- C-01 scope remains automatic chronograph + weekday + date. Month indication is excluded.
- WP-25 remains the exact-rational gear-path and conditional escapement-rate calculator.
- WP-81 defines the event vocabulary and explicit wheel-advancement rate equation.
- No escape-wheel speed may be released without the event count per cycle and event count per revolution for each independently moving wheel.

## 3. Reference A — conventional Swiss lever

### 3.1 Evidence reviewed

**A1 — Rolland, Walter-Le Berre, Saulot and Berthier, “Instrumentation of a contact with the Finite Element Method and experimental coupling: The case of the Swiss lever escapement mechanism,” Tribology International 111 (2017), DOI 10.1016/j.triboint.2017.03.012.**

The paper describes the Swiss lever mechanism as a wheel, anchor and double plate connected to the balance. It documents three phases: release, impulse and fall. Its high-speed observation bench and finite-element work address contact dynamics, including contact pressure and sliding speed. Its reported frictional-power analysis identifies release and impulse as particularly dissipative phases.

**A2 — Rolland, Saulot and Berthier, “Experimental tribological analysis of the Swiss lever escapement,” Wear (2017), DOI 10.1016/j.wear.2016.12.032.**

The experimental work uses high-speed observation of the actual contact kinematics and reports that power-reserve state influences escapement contact behavior. It describes alternating contact between escape-wheel teeth and entry/exit pallets, with impact and sliding and a third-body layer at the contact.

### 3.2 Engineering implications for C-01

- Swiss lever has a well-established event vocabulary and is an appropriate reference baseline.
- Its release, impulse and fall phases are separate events and must remain separate in event logging.
- Friction and lubrication cannot be treated as negligible; reserve state can influence contact kinematics.
- A 4 Hz target alone does not determine a final wheel speed without the actual tooth/event definition.
- The papers are useful for the measurement method and contact physics, but do not provide a C-01 geometry, tooth schedule, torque curve or validated energy budget.

### 3.3 Remaining evidence

Exact reference-calibre technical drawing, actual escape-wheel tooth count and profile, pallet geometry, lift/lock/draw/drop values, lubrication specification, shock behavior and measured torque/energy under matched reserve states remain open.

## 4. Reference B — Omega Co-Axial calibre 2500A

### 4.1 Exact technical reference

**B1 — Omega, Technical Guide TG-19-C-001-FDE, Calibre 2500A, dated 6 July 2004.** Publicly accessible technical-guide copy reviewed for this dossier.

The guide identifies Calibre 2500A as a 4 Hz / 28,800 A/h automatic Co-Axial movement, with a 44-hour stated reserve and 27 jewels. It describes a specific three-level assembly:
- intermediate wheel A;
- double coaxial wheel B, comprising escape pinion C and escape wheel D;
- pallet fork E with three ruby pallet stones F, G and H;
- balance roller K carrying ruby impulse stone J and impulse pin L.

The guide's functional sequence explicitly distinguishes:
1. balance roller unlocking the entry-side rest pallet;
2. an escape-wheel tooth delivering clockwise impulse to the balance roller;
3. opposite-direction balance motion unlocking the exit-side rest pallet;
4. a pinion tooth delivering counter-clockwise impulse through the lever impulse stone.

This is a specific documented implementation. It is not a universal description of every Co-Axial generation.

The same guide gives model-specific assembly, inspection and lubrication instructions. It requires escapement lubrication to be checked under a microscope and specifies a very small quantity of D5 on escape-wheel tooth tips and pinion teeth. This directly rules out treating the 2500A as a zero-lubrication mechanism.

### 4.2 Additional service evidence

**B2 — Omega, Working Instruction No. 54, “Checking the Co-Axial Escapement Functions,” dated 3 August 2017.**

This document distinguishes tool families by calibre group (2500, 3313, 8500, 8520, 9300 and others), requires a dedicated movement holder and microscope, and states that the complete escapement function must be checked. It notes that the Co-Axial family evolved from a two-level to a three-level arrangement. The inspection checks include locking, security clearance, and function under dynamic operation.

### 4.3 Engineering implications for C-01

- A Co-Axial challenger must be represented as its actual multiple-wheel system, not a Swiss lever with modified pallet geometry.
- The 2500A reference has distinct escape-wheel and pinion impulse paths; each wheel needs its own event count and speed.
- The manual supports a 4 Hz Co-Axial reference, but does not authorize transplanting its dimensions or event counts into C-01.
- The exact manual documents specialized checking tools and microscope-based inspection; service and verification infrastructure are real integration costs.
- The manufacturer describes reduced sliding contact and friction, but the technical guide still specifies controlled lubrication. No zero-friction or zero-lubrication claim is accepted.
- The 44-hour reserve and 2500A's dimensions are reference-calibre facts only, not C-01 targets or fit evidence.

### 4.4 Remaining evidence

For C-01, the 2500A reference needs a fully traced component/event map and exact tooth/event counts for both coaxial wheel elements before any numeric wheel speeds can be derived. A 2500A part drawing or inspected reference sample would be required to establish dimensional envelopes. No physical purchase or disassembly is authorized.

## 5. Reference C — detent / chronometer escapement

### 5.1 Evidence reviewed

**C1 — “Explained: The Detent Escapement,” SJX Watches, 8 May 2024.**

This technical editorial describes the detent as a detached single-impulse escapement, with impulse every two vibrations and a dead vibration between impulses. It explains direct impulse from the escape wheel to the balance and the traditional shock/tripping and non-self-starting limitations. It also documents wristwatch adaptations, including safety devices developed for specific modern implementations.

**C2 — “Antitripping device for watch-escapement,” U.S. patent application publication US 2006/0072376 A1.**

The patent background describes the traditional detent's sensitivity to shocks and the possibility of unintended tripping. The patent is evidence that anti-tripping solutions have been engineered; it is not evidence that any such solution meets C-01's shock requirement.

### 5.2 Engineering implications for C-01

- A traditional detent has a different impulse/event convention from a dual-impulse Swiss lever.
- Its dead vibration means beat count and wheel-advancement event count must not be equated.
- Shock-induced unintended unlocking and self-starting behavior are major wristwatch integration questions.
- Modern wristwatch implementations show that the traditional shock limitation is not an absolute impossibility, but they require specific safety engineering and validation.
- No modern detent variant is sufficiently specified in this dossier to enter a dimensioned C-01 comparison.

### 5.3 Remaining evidence

A specific wristwatch detent implementation, its technical drawings, safety mechanism, exact event sequence, shock protocol/results, assembly/service requirements and parts provenance are required before it can be treated as a live C-01 candidate.

## 6. Evidence-weighted comparison (no score)

| Topic | Swiss lever reference | Co-Axial 2500A reference | Detent reference |
|---|---|---|---|
| Mechanism specificity | General mechanism + peer-reviewed contact studies | Exact 2500A technical guide and service instruction | General family + modern wristwatch examples |
| Event convention | Conventional dual-impulse reference; confirm exact geometry | Separate escape-wheel and pinion impulse paths documented | Single impulse with dead vibration described |
| Contact/lubrication | Sliding/impact contact; lubrication and third-body effects studied | Reduced sliding contact objective; 2500A guide specifies lubrication | Direct/tangential impulse; traditional impulse surfaces generally dry |
| Service evidence | Broad mature ecosystem; C-01 service plan still needed | Dedicated tools, microscope inspection and model-specific procedure documented | Specialist and implementation-specific |
| Shock evidence | Complete fork/roller safety must be tested | Exact 2500A shock data not established by sources reviewed | Traditional shock/tripping risk; modern safety adaptations exist |
| C-01 energy/timekeeping | No C-01 measurement | No C-01 measurement | No C-01 measurement |
| C-01 package fit | Unknown | Unknown | Unknown |

No numeric ranking or weighted score is justified. Evidence quality differs by source type and reference specificity; no cross-family performance comparison under matched conditions was found.

## 7. Interim engineering disposition

1. **Swiss lever remains the P0 reference baseline.** It has the clearest general kinematic and tribological evidence, familiar event states, and a mature service context.
2. **Omega 2500A Co-Axial is the named challenger reference.** It provides a concrete 4 Hz multi-wheel implementation with a detailed public technical guide and model-specific service procedure. It is the appropriate Co-Axial case for a next event-ledger exercise, not a design to copy.
3. **Detent remains a research comparator, not a current P0 candidate.** Its event convention and shock problem are sufficiently different that a specific modern wristwatch implementation would be needed to reopen it.

This is a recommendation for the next investigation sequence, not a selection of C-01's escapement.

## 8. Required next work package — WP-83

Build a source-traceable event ledger for:
- a conventional Swiss lever reference (component-level entry and exit sequence);
- Omega Calibre 2500A (separate escape-wheel and escape-pinion sequences).

For every independently rotating wheel, record:
- exact component identity and source drawing/page;
- wheel tooth count, only if explicitly confirmed by the source;
- event type and half-cycle;
- wheel advancement per event;
- advancement events per complete balance cycle;
- advancement events per wheel revolution;
- whether the event count is directly documented, derived from the source geometry, or unresolved;
- exact-rational speed only when all inputs are confirmed.

WP-83 must not infer event counts from the name “Co-Axial,” assume both wheel elements advance identically, or convert an illustrative reference into C-01 design data. Keep all unknowns explicitly unresolved. Then pass the approved event definitions to WP-25/WP-81.

## 9. Source register

1. Rolland, J., Walter-Le Berre, H., Saulot, A., Berthier, Y. (2017). “Instrumentation of a contact with the Finite Element Method and experimental coupling: The case of the Swiss lever escapement mechanism.” *Tribology International*, 111, 176–183. DOI: 10.1016/j.triboint.2017.03.012. https://www.sciencedirect.com/science/article/pii/S0301679X17301299
2. Rolland, J., Saulot, A., Berthier, Y. (2017). “Experimental tribological analysis of the Swiss lever escapement.” *Wear*, 376–377, 1418–1428. DOI: 10.1016/j.wear.2016.12.032. https://www.sciencedirect.com/science/article/pii/S004316481630833X
3. Omega. *Technical Guide TG-19-C-001-FDE, Calibre 2500A*, 6 July 2004. Public technical-guide copy: https://boley.de/downloads/1ece3e416fd4423892bf2573756b92d1/OMEGA-2500.pdf
4. Omega. *Working Instruction No. 54 — Checking the Co-Axial Escapement Functions*, 3 August 2017. Public service-document copy: https://www.cousinsuk.com/PDF/categories/8649_WI_54_E.CHECKING%20THE%20CO-AXIAL%20ESCAPEMENT%20FUNCTIONSpdf.pdf
5. Ichim, D. (2024). “Explained: The Detent Escapement.” SJX Watches, 8 May 2024. https://watchesbysjx.com/2024/05/detent-escapement-explained.html
6. U.S. Patent Application Publication US 2006/0072376 A1. “Antitripping device for watch-escapement.” https://patents.justia.com/patent/20060072376

## 10. Release boundary

WP-82 is a source review and evidence register. It does not approve an escapement, tooth count, wheel speed, ratio, geometry, material, lubricant, supplier, or package. It authorizes no purchase, disassembly, fabrication, CAD release, assembly, merge or deployment.

**C-01 remains chronograph + weekday + date only. No month indication is added.**
