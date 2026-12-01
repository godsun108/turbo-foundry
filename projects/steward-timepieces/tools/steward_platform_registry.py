"""Validation rules for the evidence-gated STEWARD platform registry."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

REGISTRY_PATH = Path(__file__).resolve().parents[1] / "platform-registry.json"
ALLOWED_REUSE = {"R1_shared_proven_module", "R2_adapted_module",
                 "R3_purpose_built_subsystem", "unassessed"}
ALLOWED_INTERFACE_CLASSES = {"P0", "P1", "P2", "P3"}


def load_registry(path: Path = REGISTRY_PATH) -> dict[str, Any]:
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def validate_registry(registry: dict[str, Any]) -> dict[str, Any]:
    required = {"schema", "registry_id", "revision", "status", "modules",
                "interfaces", "families", "verification_evidence",
                "compatibility_matrix", "unresolved_decisions", "policy"}
    missing = sorted(required - registry.keys())
    if missing:
        raise ValueError(f"registry missing required fields: {missing}")
    if registry["schema"] != "steward.platform-registry.v1":
        raise ValueError("unsupported registry schema")
    if registry["status"] not in {"proposed_for_review", "released"}:
        raise ValueError("invalid registry status")

    modules = registry["modules"]
    interfaces = registry["interfaces"]
    families = registry["families"]
    for key, rows in (("modules", modules), ("interfaces", interfaces),
                      ("families", families)):
        if not isinstance(rows, list):
            raise ValueError(f"{key} must be a list")
        ids = [row.get("id") for row in rows]
        if any(not isinstance(value, str) or not value for value in ids):
            raise ValueError(f"every {key} entry requires an id")
        if len(ids) != len(set(ids)):
            raise ValueError(f"{key} IDs must be unique")

    module_ids = {row["id"] for row in modules}
    component_owner = {}
    for module in modules:
        if module.get("reuse_class") not in ALLOWED_REUSE:
            raise ValueError(f"invalid reuse class for module {module['id']}")
        if module.get("status") == "released" and module.get("reuse_class") == "unassessed":
            raise ValueError("released module cannot have unassessed reuse class")
        if not isinstance(module.get("evidence_references"), list):
            raise ValueError("module evidence_references must be a list")
        for component_id in module.get("component_ids", []):
            if component_id in component_owner:
                raise ValueError(f"component assigned to multiple modules: {component_id}")
            component_owner[component_id] = module["id"]

    endpoints = set()
    for interface in interfaces:
        if interface.get("interface_class") not in ALLOWED_INTERFACE_CLASSES:
            raise ValueError(f"invalid interface class: {interface.get('id')}")
        if interface.get("from") not in component_owner or interface.get("to") not in component_owner:
            raise ValueError(f"interface endpoint lacks module allocation: {interface.get('id')}")
        if interface["from"] == interface["to"]:
            raise ValueError("interface cannot connect an endpoint to itself")
        if not isinstance(interface.get("evidence_references"), list):
            raise ValueError("interface evidence_references must be a list")
        if interface.get("status") == "released":
            required_fields = ("physical_definition_status", "tolerance_status",
                               "load_definition_status", "verification_status",
                               "approval_status")
            if any(interface.get(field) in (None, "", "not_defined", "not_evaluable",
                                            "not_approved") for field in required_fields):
                raise ValueError("released interface is missing definition or approval evidence")
        endpoints.add((interface["from"], interface["to"], interface.get("type")))

    for family in families:
        if family.get("inherits_geometry_from") is not None:
            raise ValueError("family geometry inheritance must be explicit and separately controlled")
        unknown_modules = set(family.get("module_ids", [])) - module_ids
        if unknown_modules:
            raise ValueError(f"family references unknown modules: {sorted(unknown_modules)}")

    policy = registry["policy"]
    for key in ("unknowns_are_not_passes", "candidate_is_not_selected",
                "physical_dimensions_inferred", "automated_release_authority"):
        if key not in policy:
            raise ValueError(f"missing mandatory policy: {key}")
    if policy["unknowns_are_not_passes"] is not True:
        raise ValueError("unknown evidence must never be treated as a pass")
    if policy["candidate_is_not_selected"] is not True:
        raise ValueError("candidate status must not imply selection")
    if policy["physical_dimensions_inferred"] is not False:
        raise ValueError("physical dimensions must not be inferred")
    if policy["automated_release_authority"] is not False:
        raise ValueError("automated systems cannot release designs")

    return {
        "valid": True,
        "module_count": len(modules),
        "interface_count": len(interfaces),
        "family_count": len(families),
        "verification_evidence_count": len(registry["verification_evidence"]),
        "compatibility_entry_count": len(registry["compatibility_matrix"]),
        "unresolved_decision_count": len(registry["unresolved_decisions"]),
        "released_interfaces": sum(row.get("status") == "released" for row in interfaces),
    }


if __name__ == "__main__":
    print(json.dumps(validate_registry(load_registry()), indent=2))
