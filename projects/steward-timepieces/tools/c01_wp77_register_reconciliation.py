"""Validator for the WP-77 evidence-gated engineering register crosswalk."""
from __future__ import annotations
import json
from pathlib import Path

REQUIRED_AUTHORITIES = {
    "C01-WP-20", "C01-WP-21", "C01-WP-22", "C01-WP-23",
    "C01-WP-24", "C01-WP-36", "C01-WP-40", "C01-WP-73",
    "C01-WP-74", "C01-WP-75", "C01-WP-76",
}
REQUIRED_FALSE_FLAGS = {
    "component_axis_crosswalk_complete", "arbor_support_crosswalk_complete",
    "cad_bore_handoff_complete", "physical_coordinates_approved",
    "m0_realization_approved", "axial_stack_approved",
    "dimensioned_assembly_validated", "manufacturing_release",
}

class RegisterReconciliationError(ValueError):
    pass

def validate_register(data: dict) -> list[str]:
    if not isinstance(data, dict) or data.get("schema_version") != "1.0" or data.get("document_id") != "C01-WP-77":
        raise RegisterReconciliationError("unsupported schema or document id")
    authorities = data.get("source_authorities")
    if not isinstance(authorities, list):
        raise RegisterReconciliationError("source_authorities must be a list")
    ids = [x.get("document_id") for x in authorities if isinstance(x, dict)]
    if len(ids) != len(authorities) or len(ids) != len(set(ids)):
        raise RegisterReconciliationError("source authority IDs must be valid and unique")
    if not REQUIRED_AUTHORITIES.issubset(set(ids)):
        raise RegisterReconciliationError("source authority coverage incomplete")
    if any(x.get("role") != "source_of_truth" for x in authorities):
        raise RegisterReconciliationError("WP-77 may reference but not replace source authorities")
    if data.get("traceability_chain") != [
        "wp20_component_id", "wp21_axis_or_datum_id", "wp23_arbor_id",
        "wp24_support_id", "wp21_structural_member_id", "wp22_cad_bore_id"
    ]:
        raise RegisterReconciliationError("traceability chain changed")
    records = data.get("crosswalk_records")
    if not isinstance(records, list):
        raise RegisterReconciliationError("crosswalk_records must be a list")
    record_ids = [x.get("id") for x in records if isinstance(x, dict)]
    if len(record_ids) != len(records) or len(record_ids) != len(set(record_ids)):
        raise RegisterReconciliationError("crosswalk record IDs must be valid and unique")
    policy = data.get("geometry_policy", {})
    if policy.get("unknown_value", "invalid") is not None:
        raise RegisterReconciliationError("unknown physical values must remain null")
    if policy.get("coordinate_scale_approved") is not False or policy.get("m0_physical_realization_approved") is not False:
        raise RegisterReconciliationError("unapproved coordinate frame promoted")
    conflicts = data.get("scope_conflicts")
    if not isinstance(conflicts, list) or not any(
        x.get("id") == "SCOPE-MONTH-001" and
        x.get("status") == "DECIDED_EXCLUDED_FROM_C01" and
        x.get("decision") == "No month window or twelve-position month indication in C-01; month indication remains assigned to separate LUNAR design." and
        bool(x.get("authorized_by")) and bool(x.get("approval_evidence"))
        for x in conflicts if isinstance(x, dict)
    ):
        raise RegisterReconciliationError("C-01 month exclusion decision must be explicit and evidenced")
    flags = data.get("release_flags")
    if not isinstance(flags, dict) or any(flags.get(k) is not False for k in REQUIRED_FALSE_FLAGS):
        raise RegisterReconciliationError("geometry and manufacturing release gates must remain false")
    if flags.get("month_scope_decided") is not True:
        raise RegisterReconciliationError("recorded month-scope decision flag must be true")
    return [
        "schema_and_document_identity_valid",
        "source_authority_coverage_complete",
        "traceability_chain_preserved",
        "unresolved_geometry_remains_null",
        "month_scope_excluded_from_c01_with_authority",
        "no_geometry_or_manufacturing_release_claimed",
    ]

def validate_file(path: str | Path) -> list[str]:
    return validate_register(json.loads(Path(path).read_text(encoding="utf-8")))

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    print(json.dumps({"valid": True, "checks": validate_file(args.path)}, indent=2))
