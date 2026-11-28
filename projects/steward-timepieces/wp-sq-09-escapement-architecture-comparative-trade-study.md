# WP-SQ-09 — Escapement Architecture Comparative Trade Study

- **Document ID:** SEB-C01-WP-SQ-09
- **Revision:** 0.1
- **Project:** STEWARD C-01
- **Branch:** `steward/c-01-movement-foundation`
- **Status:** Preliminary comparative engineering study; no escapement selected or frozen
- **Dependencies:** WP-09, WP-25, WP-28, WP-SQ-03, WP-SQ-08
- **Scope boundary:** C-01 remains automatic chronograph + weekday + date. Month display and moon phase remain outside C-01.

## 1. Purpose and decision to be supported

Compare three escapement families for a durable, serviceable, 4 Hz target wristwatch movement:

1. Conventional Swiss lever escapement — reference architecture.
2. Co-Axial-type lever escapement — serious alternative.
3. Detent / chronometer escapement — specialist comparator and risk boundary.

The study is intended to inform the next architecture decision. It does not select a design, copy a proprietary geometry, establish freedom to operate, or demonstrate that any architecture fits the square C-01 packaging concept.

**Preliminary engineering recommendation:** retain the conventional Swiss lever as the reference baseline and carry a Co-Axial-type arrangement as the principal challenger. Keep detent as a comparator rather than a current everyday-wristwatch candidate. This is a recommendation for the next investigation stage, not an approved design decision.

## 2. Controlled inputs and known unknowns

| Item | Current basis | Status |
|---|---|---|
| Balance frequency | 4 Hz / 28,800 vph | Preliminary project target |
| Full balance cycle | 0.25 s at exactly 4 Hz | Derived target |
| Half-cycle / beat interval | 0.125 s at exactly 4 Hz | Derived target |
| Balance inertia | Measurement or supplier data required | Open |
| Hairspring stiffness | Measurement or supplier data required | Open |
| Escape-wheel tooth count | No value assigned | Open |
| Escape-wheel event convention | Must be defined by selected architecture | Open |
| Pallet / impulse geometry | No geometry assigned | Open |
| Lift angle | Must be determined for selected escapement and timing instrument | Open |
| Lubricant and application | Requires validated design/process data | Open |
| Shock requirement | Requires approved standard or project protocol | Open |
| Torque and energy envelope | WP-27/WP-28 measurement evidence required | Open |
| Physical packaging | Square layout is conceptual; coordinates and clearances are not released | Open |

The nominal frequency does not uniquely determine escape-wheel speed. WP-SQ-08 and WP-25 remain the calculation authorities. Do not insert a tooth count or assume that every architecture uses the same number of wheel-advancement events per balance cycle.

## 3. Architecture descriptions

### 3.1 Conventional Swiss lever

A toothed escape wheel interacts with two pallet stones carried by a fork. The fork alternately locks and releases the escape wheel and transmits impulse to the balance through the impulse-jewel / fork interface. The balance is substantially detached from the escapement during much of its oscillation.

Engineering characteristics:
- Mature, widely used wristwatch architecture with extensive manufacturing, adjustment, repair and service knowledge.
- The locking, release, impulse, drop, draw and safety functions are established and can be measured against a defined geometry.
- Sliding contact occurs at pallet/escape-wheel interfaces; lubrication condition, friction, wear and contamination are important reliability variables.
- Shock safety depends on the complete fork, roller, guard and banking geometry; the architecture is not inherently shock-proof.
- A large existing ecosystem of technical knowledge and watchmaker familiarity is a practical advantage, but does not substitute for C-01-specific validation.

### 3.2 Co-Axial-type lever escapement

The Co-Axial family uses a more complex escape-wheel and lever arrangement to separate and alter the impulse and locking interactions compared with a conventional Swiss lever. The design objective is to reduce sliding friction at important impulse interfaces. Exact geometry and event conventions depend on the specific implementation.

Engineering characteristics:
- Reduced sliding friction at selected impulse contacts is a central design objective; this must not be interpreted as zero friction or zero lubrication everywhere.
- More complex wheel, tooth, pallet and lever geometry increases the burden of dimensional control, manufacture, assembly, adjustment and inspection.
- The architecture needs its own event-to-wheel-advance model. Do not reuse the Swiss-lever one-tooth-per-beat assumption without proving that it applies to the selected geometry.
- Potential benefits in friction and lubrication stability must be weighed against precision manufacture, specialized service knowledge, parts availability and the cost of obtaining repeatable geometry.
- A Co-Axial-type study is not authorization to reproduce proprietary dimensions, drawings, tooth forms or protected implementations.

### 3.3 Detent / chronometer escapement

A detent escapement can deliver impulse more directly to the balance and can reduce sliding friction at the impulse interface. Traditional detent forms are, however, sensitive to shock and unintended unlocking.

Engineering characteristics:
- Attractive for chronometric efficiency and low-friction impulse in controlled conditions.
- Shock-induced unlocking or interruption is a significant concern for a daily-wear wristwatch exposed to normal wrist impacts.
- Shock-resistant variants and safety mechanisms would require a separate detailed study; no such variant is assumed here.
- Specialist construction, adjustment and service burden are likely to be materially higher than the conventional lever baseline.
- Retain as a reference architecture for understanding efficiency and oscillator interaction, not as the leading C-01 candidate at this stage.

## 4. Comparative engineering matrix

Legend: **Favourable** = a relative architectural advantage; **Conditional** = depends on selected implementation and evidence; **Concern** = a known burden or risk. These are qualitative engineering judgments, not measured C-01 scores.

| Criterion | Swiss lever | Co-Axial-type | Detent |
|---|---|---|---|
| Wristwatch service maturity | Favourable | Conditional; more specialized | Concern; specialist |
| Manufacturing familiarity | Favourable | Concern; more exacting geometry | Concern; specialist |
| Sliding friction at impulse interfaces | Concern; sliding contact present | Favourable objective; must verify actual contacts | Favourable objective |
| Lubrication sensitivity | Requires controlled pallet/escape-wheel lubrication | Reduced lubrication objective at selected contacts; other lubrication remains | Low-friction impulse objective; implementation-specific |
| Shock robustness | Conditional; mature safety arrangements available | Conditional; validate complete safety arrangement | Concern for traditional detent |
| Adjustment complexity | Favourable relative baseline | Concern; specialized geometry and setup | Concern |
| Event / speed model readiness | Established conventional reference convention | Must derive from exact selected implementation | Must derive from exact selected implementation |
| Parts / service ecosystem | Favourable | Conditional; depends on supply and expertise | Concern |
| Square-package suitability | Unknown; needs layout | Unknown; potentially more demanding component envelope | Unknown |
| Energy performance in C-01 | Unmeasured | Unmeasured | Unmeasured |
| Chronograph-load compatibility | Unmeasured in C-01 | Unmeasured in C-01 | Unmeasured in C-01 |
| Design freedom / IP review | Requires original design and review | Requires careful IP and implementation review | Requires original design and review |

No numerical weighted score is assigned. Weighting the criteria before agreeing the product priorities would create false precision. In particular, no friction coefficient, energy saving, service interval, rate improvement, shock rating or manufacturing cost is claimed.

## 5. Kinematic event conventions and WP-SQ-08 interface

WP-SQ-08 defines the general relationship:

`n_escape = 60 × (f × b) / L`

where:
- `f` is complete balance cycles per second;
- `b` is the defined number of wheel-advancement events per complete balance cycle;
- `L` is the corresponding number of advancement events per escape-wheel revolution.

For the conventional Swiss lever comparison case only, WP-SQ-08 uses two advancement events per complete cycle and one tooth advance per event. If the escape wheel has `N` teeth, then `b = 2`, `L = N`, and at 4 Hz:

`n_escape = 480 / N rpm`

This is a conditional comparison relationship, not a selected C-01 tooth count or validated geometry.

For a Co-Axial-type or detent implementation, define the event sequence from the selected actual mechanism:
1. Identify every distinct escape-wheel and impulse-wheel element.
2. Identify which element advances at each event.
3. Define the event boundary consistently (release, advancement, impulse and locking are not interchangeable labels).
4. Count advancement events per complete balance cycle.
5. Count the corresponding events per revolution of each wheel.
6. Derive each wheel's speed and gear-train relationship independently.
7. Reconcile the ideal kinematics with measured fixture behavior before design release.

Do not force a multi-wheel escapement into a single-wheel Swiss-lever equation. WP-25 remains the exact-rational train-path authority once the real shaft and mesh graph is defined.

## 6. C-01 system-level implications

### 6.1 Chronograph load

The chronograph adds a selectable mechanical load to the going train. Each escapement candidate must be evaluated in matched chronograph-stopped and chronograph-running conditions, at comparable reserve state, position, temperature and stabilization interval.

Required observations:
- balance frequency, rate, amplitude and beat error;
- barrel and relevant train torque/speed at defined measurement planes;
- escapement event timing and impulse behavior where measurable;
- chronograph state, clutch state and counter state;
- transient behavior at start, stop and reset;
- repeatability across the approved reserve envelope.

A lower-friction escapement does not automatically guarantee acceptable chronograph-on performance. The complete train, coupling, counter loads, calendar interaction and barrel torque curve govern the result.

### 6.2 Square movement packaging

The current SQ-A concept places a central mechanical core within a square plate concept. No real coordinates or dimensions are released. The escapement study must eventually reserve space for:
- balance wheel and hairspring breathing envelope;
- pallet fork / lever sweep and banking;
- escape-wheel axis and final-stage gear mesh;
- shock-protection components and jewel settings;
- adjustment and timing access;
- assembly and service tool access;
- bridges, screws, endshake and side-shake control.

The Co-Axial-type alternative may introduce additional wheel and lever packaging demands. These cannot be judged from a conceptual block diagram; they require dimensioned component envelopes and a tolerance-aware layout. No architecture is declared compatible with the square package yet.

### 6.3 Serviceability and longevity

The intended product is a durable, maintainable mechanical watch. Serviceability is therefore a design requirement, not a later marketing claim. Each candidate must have:
- documented inspection and lubrication points;
- accessible adjustment and banking provisions;
- replaceable wear components;
- an executable assembly and verification sequence;
- available technical documentation and realistic parts sourcing;
- repeatable post-service timing and amplitude acceptance.

## 7. Recommended investigation sequence

| Gate | Work | Required output | Exit condition |
|---|---|---|---|
| G1 | Define product priorities and comparison weights | Approved trade-study criteria | User / design authority approval |
| G2 | Establish exact event diagrams for Swiss lever and selected Co-Axial reference | Event-state tables and wheel-advance counts | Independent kinematic review |
| G3 | Obtain representative technical references or physical samples | Traceable drawings, manuals or measured sample records | Applicability and provenance reviewed |
| G4 | Build parameterized escapement envelope models | Wheel, fork, roller, balance and clearance envelopes | Inputs traceable; no invented dimensions |
| G5 | Compare ideal kinematics and energy interfaces | Speed paths and measurement plan | WP-25 / WP-28 interface review |
| G6 | Conduct shock, wear, lubrication and service FMEA | Failure analysis and test requirements | Risks and controls accepted |
| G7 | Select candidate architecture | Signed decision record | Design authority approval |
| G8 | Prototype and instrument | Measured timing, amplitude, torque, event and shock results | Approved acceptance criteria met |

## 8. Evidence and references

The following sources inform the qualitative comparison. Manufacturer statements are identified as such and are not treated as independent proof of C-01 performance.

1. **Horology Atlas — Detached lever escapement.** Describes the pallet fork, impulse pin, detached balance arc, safety action and lubrication requirement.  
   https://horologyatlas.com/escapements/lever-escapement

2. **Rolland et al., Tribology International (2017) — Instrumentation of a contact with the Finite Element Method and experimental coupling: The case of the Swiss lever escapement mechanism.** Peer-reviewed technical study of Swiss-lever contact dynamics; describes release, impulse and fall phases and frictional dissipation.  
   https://www.sciencedirect.com/science/article/pii/S0301679X17301299

3. **Hodinkee — In-Depth: The Modern Watch Escapement, And How It Got That Way.** Technical editorial context for modern escapement families, including Co-Axial development and impulse arrangement.  
   https://www.hodinkee.com/articles/the-modern-watch-escapement-and-how-it-got-that-way

4. **Omega official user manual — Co-Axial escapement statement.** Manufacturer states that its Co-Axial escapement reduces friction and lubrication need. Treat this as a manufacturer claim requiring independent validation for any C-01 implementation.  
   https://media.omegawatches.com/documents/manuals/31032425004001_User_Manual_EN.pdf

5. **Hodinkee — Watch 101: Detent Escapement.** Explains direct impulse, low lubrication requirement, shock-triggered release risk and lack of self-starting in traditional detent forms.  
   https://www.hodinkee.com/watch101/detent-escapement

6. **Horology Atlas — Escapement Encyclopedia.** Comparative reference for lever, detent and Co-Axial family descriptions.  
   https://horologyatlas.com/escapements

The source set is an initial study bibliography, not a complete technical design package. Before detailed design, obtain exact technical drawings and manuals for the chosen reference implementation and record revision, applicability, permissions and provenance.

## 9. Risks, assumptions and exclusions

- Qualitative comparisons are not test results.
- Co-Axial benefits described by its manufacturer are not accepted as measured C-01 gains.
- No architecture is assumed to have zero friction, zero lubrication, immunity to shock or a guaranteed service interval.
- No escape-wheel tooth count, tooth form, pallet angle, lock, draw, drop, lift angle, impulse geometry, material, lubricant, tolerance or component dimension is assigned.
- No energy, amplitude, rate, power-reserve, shock or chronograph performance is predicted.
- No candidate is proven to fit the square C-01 packaging concept.
- No proprietary geometry is copied or declared free to use.
- No purchase, disassembly, destructive test or physical prototype is authorized by this study.

## 10. Acceptance criteria

This study is acceptable as a preliminary trade study only when:
1. All three architectures are compared against the same product-level criteria.
2. The qualitative nature of each judgment is explicit.
3. Swiss lever event assumptions are isolated from other architecture families.
4. WP-25 and WP-SQ-08 remain the kinematic authorities; no duplicate or conflicting calculator is introduced.
5. Chronograph load, square packaging, shock safety, lubrication and serviceability are treated as system-level requirements.
6. Every quantitative design input remains TBD unless supported by traceable source data or measurement.
7. The recommendation is clearly non-binding and no design is frozen.

## 11. Disposition and next action

**Disposition:** retain conventional Swiss lever as the reference baseline; continue Co-Axial-type architecture as the principal challenger; keep detent as a specialist comparator. No escapement is selected.

**Next engineering action:** prepare architecture-specific event-state diagrams and parameterized component-envelope definitions for the Swiss lever baseline and Co-Axial challenger. This will establish the inputs needed for a genuine geometry and packaging comparison without inventing dimensions or tooth counts.

No merge or deployment is authorized by this work package.
