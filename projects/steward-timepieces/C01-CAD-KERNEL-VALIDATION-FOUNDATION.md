# C-01 CAD Kernel Validation Foundation — Rev 0.1

**Status:** Validation infrastructure foundation; not a movement CAD release  
**Branch:** `steward/c01-cad-kernel-validation-v1`  
**Baseline:** SMEP-001 integration branch head `2b2f476bb9b618041a9cd484b93a589cda746d30`

## 1. Purpose

Establish a reproducible, open-source exact-geometry kernel gate before converting the existing analytical gear and movement-layout work into kernel-backed CAD. This work does not change the C-01 architecture, select a going-train candidate, or assign physical dimensions.

## 2. Kernel and execution boundary

The initial automated kernel is OpenCascade through the `cadquery-ocp` Python distribution. CI installs it in an isolated Python virtual environment on a GitHub-hosted Ubuntu runner. The existing self-hosted Foundry standards job remains independent and unchanged in execution environment.

The first acceptance probe verifies:
- construction of valid boundary-representation solids;
- exact Boolean common/intersection operation;
- validity of the Boolean result;
- STEP export;
- STEP re-import and validity of the restored solid.

The probe uses overlapping unit-test boxes only. These fixtures demonstrate kernel capability, not watch geometry, gear contact, tooth interference, strength, tolerances, or physical fit.

## 3. Next engineering increments

1. Convert the controlled WP-71/WP-72 rack-generated 2-D tooth outlines into closed kernel wires and faces, preserving source IDs, module, pressure angle, profile shift, backlash allocation, and revision provenance.
2. Extrude controlled gear blanks and tooth profiles into provisional 3-D solids with explicitly supplied face widths and axial datums. Do not invent missing dimensions.
3. Validate individual solids, root fillets, tip thickness, and gear-pair Boolean clearances over a full rotation. Distinguish true solid intersection from intended contact and from numerical tolerance.
4. Implement continuous-phase clearance bounds or a sufficiently conservative adaptive method with a documented error bound; sampled poses alone are not a proof.
5. Extend the WP-20 layout contract with evidence-backed XY/Z envelopes, pivots, bearings, bridges, plate, rotor and case constraints.
6. Close the P0 energy and kinematic inputs before selecting a going-train candidate or dimensioning the complete train.

## 4. Required evidence for a CAD result

Every generated part and assembly must carry:
- stable part/feature identifier and source work-package revision;
- explicit units and coordinate/datum convention;
- source parameters and their evidence class (measured, supplier-confirmed, derived, or assumption);
- kernel/version and operation log;
- shape validity and Boolean/clearance result;
- exported STEP artifact and round-trip validation;
- unresolved assumptions and limitations.

## 5. Release boundary

Passing the kernel acceptance job means only that the software kernel can perform the tested operations. It does not validate any C-01 gear geometry or movement. No architecture selection, dimensional freeze, manufacturing drawing, supplier contact, purchasing, fabrication, or physical release is authorized by this package.
