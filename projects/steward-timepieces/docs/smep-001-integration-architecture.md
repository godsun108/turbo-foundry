# SMEP-001 — Sovereign Mechanical Engineering Platform Integration Architecture

- **Document ID:** SMEP-001-ARCH-001
- **Revision:** 0.1
- **Status:** Proposed integration architecture; implementation is incremental
- **Initial application:** STEWARD C-01
- **Repository authority:** `godsun108/turbo-foundry`

## 1. Purpose

SMEP-001 integrates mechanical-engineering capabilities already present across the user's repositories. It does not replace C-01, EIDOLON, Portal, MINT, or Turbo Foundry. It reuses working systems through explicit interfaces, preserves each repository's authority, and avoids duplicate implementations.

## 2. Existing capability inventory and boundaries

| System | Verified reusable capability | SMEP-001 role | Boundary |
|---|---|---|---|
| Turbo Foundry / C-01 | Requirements, 67 numbered work packages, calculation tools, tests, square-layout studies, chronograph viewer, escapement event map | Engineering source of truth and release/evidence lifecycle | Existing C-01 documents remain authoritative; SMEP does not overwrite them |
| Virtual Human Engine | Deterministic signed-distance field, mesh extraction recipe, mesh topology checks, experimental rigging | Geometry research patterns and future animation techniques | Human mesh code is not a watch CAD kernel or mechanical solver |
| The Portal | Three.js / GLTFLoader viewer, imported-mesh inspection, canonical asset manifests and hashes | Interactive visualization host and possible model presentation layer | Viewer is not CAD, contact mechanics, or design validation |
| MINT Capital Engine | Opportunity pipeline, explicit authorization boundaries, zero-spend order simulation | Supplier/opportunity, procurement and cost workflow patterns | No supplier, quote, purchase or financial action is implied |
| Mechanical Obsessions | User-identified engineering media/production system; repository identity and implementation not yet verified | Potential technical communication and production layer | No code integration until repository and rights/approval boundaries are identified |
| Sovereign-Core / AEGIS-Q | Governance and authority-request principles identified in project context | Change approval and human authorization pattern | SMEP cannot self-approve a design, spend, supplier order or release |

## 3. Layered architecture

1. **Requirements and configuration authority:** C-01 requirements, design authority decision register, controlled revisions and named design baselines.
2. **Calculation and kinematics:** existing C-01 Python tools, extended only where a specific gap is demonstrated.
3. **Parametric geometry:** evidence-gated C-01 CAD skeleton and future solid-model adapter. Mesh generation may assist visualization, but manufacturing geometry must retain dimensions, constraints and datums.
4. **Motion and contact screening:** explicit event maps, sampled pose packages and bounded analysis. Each result must state whether it is kinematic, geometric, dynamic, or physically measured.
5. **Visualization:** standalone browser tools first; optional Portal/Three.js integration after data contracts are stable.
6. **Verification and evidence:** unit tests, revision identifiers, source/evidence provenance, reproducible fixtures, test reports and controlled acceptance.
7. **Supply and production operations:** MINT-derived workflow patterns, with human authorization before external commitments or spending.
8. **Technical communication:** Mechanical Obsessions integration only after repository discovery and approval of each published claim.

## 4. Data contracts

Every engineering package should carry, as applicable:
- project and component identifiers;
- candidate/configuration revision;
- requirements, datum and interface-baseline revisions;
- units and coordinate frame;
- source revision and evidence identifier;
- status (`illustrative`, `candidate`, `reviewed`, `approved`, `measured`);
- assumptions and limitations;
- calculation/model version;
- explicit distinction between synthetic fixtures, calculated outputs and measured results.

No geometry or acceptance limit may be silently defaulted. A missing value remains unknown or blocks the relevant operation.

## 5. Initial implementation slice

The first slice adds a conditional Swiss-lever event/kinematic calculation and a standalone interactive event explorer. It uses existing WP-SQ-09 and WP-SQ-10 functional definitions and WP-09 / WP-28 timing basis. It does not select a tooth count, pallet geometry, lift angle, impulse convention, material, tolerance or escapement architecture for C-01.

The model requires explicit inputs for oscillator frequency, events per cycle, escape-wheel tooth count, teeth advanced per event, duration, event convention, source revision and evidence identifier. At the current 4 Hz project target, a two-event-per-cycle reference convention yields an ideal event interval of 0.125 s. That convention remains conditional on the selected escapement geometry. Wheel speed is calculated only after a tooth count and advancement convention are supplied.

## 6. Geometry and CAD strategy

- Retain the C-01 CAD skeleton's evidence/provenance gate.
- Reuse EIDOLON's procedural field/mesh extraction concepts only as a geometry-generation research adapter.
- Use solid CAD with explicit dimensions, datums, constraints and exportable neutral formats for manufacturing handoff.
- Use triangle meshes for visualization, topology checks and rendering; do not treat a mesh count or rendered image as proof of tolerance, contact, strength or manufacturability.
- Evaluate a parametric solid-CAD backend as a separate dependency decision; do not introduce it until the current data model and offline build requirements are established.

## 7. Safety, authority and release rules

- Human design authority approves architecture, geometry release, test limits and design freeze.
- Human authorization is required before supplier contact as the user, procurement, payment, contractual commitment or external publication.
- No generated model is labelled production-ready without dimensional, material, tolerance, process and inspection evidence.
- No animation is labelled a physical simulation unless the underlying model actually solves the stated physics and has validation evidence.
- Changes are developed on feature branches and proposed through reviewable pull requests; no automatic merge or design approval.

## 8. Acceptance criteria for SMEP-001 foundation

1. Existing C-01 work remains intact and referenced, not duplicated.
2. New event model rejects missing provenance, unsupported architecture and invalid numerical inputs.
3. Unit tests cover frequency/event timing, explicit tooth-count dependence, alternating event labels and invalid inputs.
4. Browser explorer works without network dependencies and clearly labels the display as a schematic, not a physical simulation.
5. Every output retains explicit assumptions and limitations.
6. No external spend, supplier communication or publication occurs.

## 9. Open decisions

- Identify the exact Mechanical Obsessions repository or workflow.
- Decide whether the Portal should host the explorer or merely link to the standalone C-01 dashboard.
- Select a solid-CAD backend after testing installation, offline reproducibility, licensing and STEP export.
- Resolve the actual escapement architecture and event convention through the controlled C-01 decision process.
- Define tooth/pallet geometry only after necessary source data, measurement basis and design authority approvals exist.
