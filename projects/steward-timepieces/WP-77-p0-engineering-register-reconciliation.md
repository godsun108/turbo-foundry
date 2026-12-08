# WP-77 — P0 Engineering Register Reconciliation and CAD Handoff

**Document ID:** C01-WP-77  
**Revision:** 0.2  
**Status:** Month-scope decision recorded; physical geometry remains unreleased  
**Program:** STEWARD C-01  
**Predecessors:** WP-20 through WP-24, WP-36, WP-40, WP-73 through WP-76, Design Authority Decision Register 01  
**Next gate:** source-backed component/axis/arbor/support/bore crosswalk and controlled downstream propagation of the approved month-scope decision

## 1. Purpose

Establish one traceable reconciliation layer across the existing C-01 functional component, structural datum, arbor, support, CAD-bore, chronograph-component, and physical-layout registers. WP-77 does not replace those owning work packages and does not create a second geometry authority.

The purpose is to make their relationships auditable while preserving unresolved physical values as null/TBD. This package is a register-integration specification, not a dimensioned movement, a selected architecture, or a manufacturing release.

## 2. Existing authorities retained

| Domain | Existing authority | WP-77 treatment |
|---|---|---|
| Functional components and interfaces | WP-20 | Source component IDs and role definitions; do not redefine |
| Master datum, structural zones, axes and support references | WP-21 | Preserve datum IDs; physical realization remains evidence-gated |
| Plate, bridge, bearing-bore and keepout CAD input | WP-22 | Handoff only from explicit sourced geometry |
| Arbor coordinates and gear-center relationships | WP-23 | Preserve candidate status and source provenance |
| Arbor-to-support-to-member-to-bore integration | WP-24 | Use its referential checks; do not infer bearing design |
| Chronograph component primitives and interfaces | WP-36 | Keep chronograph part geometry separate from P0 core geometry |
| Chronograph physical envelope and motion screening | WP-40 | Use only explicit candidate placements and stated limitations |
| Prototype staging and make/buy strategy | WP-73 | P0/P1 boundary and no procurement authority |
| P0 core interface baseline | WP-74 | Existing JSON remains the P0 functional interface source |
| P0 going-train topology | WP-75 | Functional path authority; physical train remains open |
| P0 candidate synthesis | WP-76 | Candidate set remains unselected |

## 3. Reconciliation chain

The required traceability chain is:

`WP-20 component → WP-21 axis/datum → WP-23 arbor → WP-24 support → WP-21 structural member → WP-22 CAD bore`

Chronograph-only objects may additionally reference WP-36 component/interface IDs and WP-40 physical-layout records. A P0 component may map to more than one physical part, and multiple functional roles may eventually share a physical arbor or component; the register must not assume one-to-one mapping.

Every populated physical field must carry:
- value and unit;
- evidence classification: measured, supplier-confirmed, controlled-CAD, derived, or explicitly approved assumption;
- evidence identifier and source revision;
- datum reference where applicable;
- tolerance and inspection method when defined;
- review/approval state.

Unknown values remain null or TBD. Zero is a valid physical value only when explicitly sourced and physically meaningful; it must never be used as a missing-value placeholder.

## 4. Register layers and ownership

WP-77 defines a crosswalk, not a replacement master database. The source registers remain authoritative for their own records.

1. **Functional layer:** WP-20 component IDs and interfaces.
2. **Datum/structural layer:** WP-21 datum, axis, member and support identifiers.
3. **Arbor/mesh layer:** WP-23 arbor and mesh candidate IDs, coordinates and evidence.
4. **Support layer:** WP-24 support links, structural member links and axial support-plane references.
5. **CAD handoff layer:** WP-22 bore, plate, bridge and keepout inputs.
6. **Chronograph layer:** WP-36 component/interface IDs and WP-40 layout records.
7. **P0 program layer:** WP-73 staging, WP-74 interfaces, WP-75 power-path graph and WP-76 candidates.

A source identifier is copied only as a reference. WP-77 must not silently rename, reinterpret, or mutate its source record.

## 5. Month-indication scope decision — RESOLVED

**Design-authority decision:** C-01 has no month window and no twelve-position month indication. The month indication is excluded from the C-01 display and complication baseline and remains assigned to the separate LUNAR design.

This decision was explicitly provided by the user/design authority on 2026-12-08. It resolves the scope question for C-01; it does not approve or imply any physical geometry.

The reviewed source records that require controlled downstream reconciliation are:
- WP-20 Rev 0.6, which includes twelve-position month indication in its functional/display baseline;
- WP-21 Rev 0.1, which says month indication is outside the current C-01 baseline;
- Design Authority Register D-008, which assigns month display outside C-01 to LUNAR;
- WP-73 Rev 0.1, which includes month indication in its stated C-01 baseline.

The design decision is recorded here without silently rewriting those owning source documents. Their month references must be reconciled through controlled revisions before dependent requirements, interfaces, calendar energy/load assumptions, dial/window packaging, CAD handoffs and verification plans are treated as fully aligned.

No month window, month hand, month wheel, month mechanism geometry, or associated C-01 packaging allowance is to be generated. The weekday/date baseline remains in scope. No LUNAR geometry is authorized by this decision.


## 6. Physical geometry release rules

The following remain separate release gates:
- approved movement/case envelope and physical realization of M0;
- controlled component geometry and arbor XY coordinates;
- approved gear schedule, module/tooth system and center-distance tolerance;
- bearing/pivot/jewel definitions and support topology;
- plate/bridge outlines, thicknesses, bores and keepouts;
- axial stack, endshake/side-shake and tolerance allocation;
- chronograph architecture and its source-arbor interface;
- assembly path, tool access, serviceability and inspection method.

A valid register link is not proof of dimensional compatibility. A nominal gear-center calculation is not tooth-contact proof. A CAD face or solid is not a validated assembly. A successful STEP round-trip is not a manufacturing release.

## 7. Validation and acceptance

The WP-77 machine-readable crosswalk is `data/c01-wp77-engineering-register-reconciliation.json`. The validator checks schema identity, source-authority coverage, unique crosswalk identifiers, explicit unresolved geometry, the recorded C-01 month exclusion decision, and false geometry/manufacturing release flags.

Acceptance requires:
- all source IDs resolve to their owning registers;
- no physical value is invented or copied from a synthetic test fixture;
- every populated geometry field has provenance and datum traceability;
- the approved month exclusion is reflected in this reconciliation record, with owning-source revisions still tracked as downstream work;
- CAD handoffs are generated only from approved, complete source records;
- independent review confirms that the crosswalk has not become a competing design authority.

## 8. Release boundary

WP-77 authorizes no architecture selection, dimension freeze, procurement, supplier contact, external spend, fabrication, manufacturing release, PR merge, or deployment. It is an integration and traceability control only.

**Success criterion:** one auditable path from functional component identity to structural support and CAD handoff, with the month scope decided and unresolved physical geometry clearly held rather than guessed.