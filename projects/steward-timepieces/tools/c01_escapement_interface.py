"""Evidence-gated C-01 escapement interface register and event-ledger validator.

This module formalizes WP-SQ-10's ten open interfaces and event vocabulary.
It does not select an escapement, infer an event convention, synthesize geometry,
or assert that an event sequence is mechanically realizable.
"""
from __future__ import annotations
from math import isfinite
from typing import Any

INTERFACE_REQUIREMENTS = {
    "ESC-IF-01": ("final_train_to_escape_wheel", "Final going-train arbor to escape-wheel input"),
    "ESC-IF-02": ("wheel_to_locking_member", "Escape-wheel locking surface to locking pallet/lever"),
    "ESC-IF-03": ("wheel_to_impulse_member", "Escape-wheel impulse surface to impulse recipient"),
    "ESC-IF-04": ("lever_to_balance", "Lever/fork to balance roller/impulse jewel"),
    "ESC-IF-05": ("balance_safety", "Balance/roller to safety element"),
    "ESC-IF-06": ("lever_banking", "Lever/fork to banking limits"),
    "ESC-IF-07": ("structural_support", "Moving elements to plate/bridge/jewel supports"),
    "ESC-IF-08": ("lubrication_process", "Contact pairs to lubrication process"),
    "ESC-IF-09": ("shock_protection", "Escapement to shock-protection system"),
    "ESC-IF-10": ("timing_measurement", "Escapement to timing instrument"),
}
ARCHITECTURES = {"swiss_lever_reference", "coaxial_family_comparator", "detent_comparator"}
EVENT_TYPES = {
    "unlock", "release", "wheel_advancement", "impulse", "lock",
    "drop", "banking", "safety", "detached_arc", "return"
}
STATUSES = {"open", "candidate", "reviewed", "approved", "measured"}


class EscapementInterfaceError(ValueError):
    pass


def _text(value: Any, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise EscapementInterfaceError(f"{name} is required")
    return value


def _number(value: Any, name: str) -> float:
    if isinstance(value, bool):
        raise EscapementInterfaceError(f"{name} must be finite numeric")
    try:
        result = float(value)
    except (TypeError, ValueError) as exc:
        raise EscapementInterfaceError(f"{name} must be finite numeric") from exc
    if not isfinite(result):
        raise EscapementInterfaceError(f"{name} must be finite numeric")
    return result


def starter_register(candidate_id: str, architecture_id: str, source_revision: str) -> dict[str, Any]:
    """Create an explicitly OPEN interface register; no geometry or event defaults."""
    _text(candidate_id, "candidate_id")
    _text(source_revision, "source_revision")
    if architecture_id not in ARCHITECTURES:
        raise EscapementInterfaceError("unsupported architecture_id")
    return {
        "schema": "steward.c01.escapement-interface-register.v1",
        "candidate_id": candidate_id,
        "architecture_id": architecture_id,
        "configuration_revision": "UNASSIGNED",
        "source_revision": source_revision,
        "design_authority_status": "not_selected",
        "components": [],
        "contact_pairs": [],
        "interfaces": [
            {
                "interface_id": iid,
                "interface_type": kind,
                "description": description,
                "from_component_id": None,
                "to_component_id": None,
                "definition": None,
                "geometry_ref": None,
                "evidence_id": None,
                "source_revision": source_revision,
                "status": "open",
            }
            for iid, (kind, description) in INTERFACE_REQUIREMENTS.items()
        ],
        "event_ledger": [],
        "physical_validation": False,
    }


def validate_register(register: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(register, dict):
        raise EscapementInterfaceError("register must be an object")
    for field in ("candidate_id", "configuration_revision", "source_revision"):
        _text(register.get(field), field)
    architecture = register.get("architecture_id")
    if architecture not in ARCHITECTURES:
        raise EscapementInterfaceError("unsupported architecture_id")
    if register.get("design_authority_status") not in ("not_selected", "candidate", "approved"):
        raise EscapementInterfaceError("invalid design_authority_status")
    components = register.get("components")
    if not isinstance(components, list):
        raise EscapementInterfaceError("components must be a list")
    component_ids = []
    for item in components:
        cid = _text(item.get("component_id"), "component_id")
        component_ids.append(cid)
        _text(item.get("role"), f"{cid}.role")
        _text(item.get("source_revision"), f"{cid}.source_revision")
        if item.get("status") not in STATUSES:
            raise EscapementInterfaceError(f"{cid}.status is invalid")
        if item["status"] != "open":
            _text(item.get("evidence_id"), f"{cid}.evidence_id")
            _text(item.get("definition"), f"{cid}.definition")
    if len(component_ids) != len(set(component_ids)):
        raise EscapementInterfaceError("component IDs must be unique")

    interfaces = register.get("interfaces")
    if not isinstance(interfaces, list):
        raise EscapementInterfaceError("interfaces must be a list")
    interface_ids = [item.get("interface_id") for item in interfaces]
    if len(interface_ids) != len(set(interface_ids)):
        raise EscapementInterfaceError("interface IDs must be unique")
    if set(interface_ids) != set(INTERFACE_REQUIREMENTS):
        raise EscapementInterfaceError("interface register must contain exactly ESC-IF-01 through ESC-IF-10")
    unresolved = []
    for item in interfaces:
        iid = item["interface_id"]
        expected_type, _ = INTERFACE_REQUIREMENTS[iid]
        if item.get("interface_type") != expected_type:
            raise EscapementInterfaceError(f"{iid} interface_type does not match WP-SQ-10")
        status = item.get("status")
        if status not in STATUSES:
            raise EscapementInterfaceError(f"{iid}.status is invalid")
        if status == "open":
            unresolved.append(iid)
            continue
        for field in ("from_component_id", "to_component_id", "definition", "evidence_id", "source_revision"):
            _text(item.get(field), f"{iid}.{field}")
        if item["from_component_id"] not in component_ids or item["to_component_id"] not in component_ids:
            raise EscapementInterfaceError(f"{iid} endpoints must reference declared components")
        if item["from_component_id"] == item["to_component_id"]:
            raise EscapementInterfaceError(f"{iid} endpoints must be distinct")
        if status in ("reviewed", "approved", "measured") and not item.get("geometry_ref"):
            raise EscapementInterfaceError(f"{iid} reviewed-or-higher status requires geometry_ref")

    pairs = register.get("contact_pairs")
    if not isinstance(pairs, list):
        raise EscapementInterfaceError("contact_pairs must be a list")
    pair_ids = []
    for pair in pairs:
        pid = _text(pair.get("contact_pair_id"), "contact_pair_id")
        pair_ids.append(pid)
        for field in ("component_a_id", "surface_a_id", "component_b_id", "surface_b_id", "function", "source_revision"):
            _text(pair.get(field), f"{pid}.{field}")
        if pair["component_a_id"] not in component_ids or pair["component_b_id"] not in component_ids:
            raise EscapementInterfaceError(f"{pid} references an undeclared component")
        if pair["component_a_id"] == pair["component_b_id"]:
            raise EscapementInterfaceError(f"{pid} must connect distinct components")
        if pair.get("status") not in STATUSES:
            raise EscapementInterfaceError(f"{pid}.status is invalid")
        if pair["status"] != "open":
            _text(pair.get("evidence_id"), f"{pid}.evidence_id")
            _text(pair.get("geometry_ref"), f"{pid}.geometry_ref")
    if len(pair_ids) != len(set(pair_ids)):
        raise EscapementInterfaceError("contact_pair IDs must be unique")

    event_result = analyze_event_ledger(register.get("event_ledger", []), component_ids, pair_ids)
    return {
        "candidate_id": register["candidate_id"],
        "architecture_id": architecture,
        "component_count": len(components),
        "contact_pair_count": len(pairs),
        "interface_count": len(interfaces),
        "unresolved_interfaces": unresolved,
        "event_count": event_result["event_count"],
        "event_ledger_valid": True,
        "interface_definition_complete": not unresolved,
        "design_authority_status": register["design_authority_status"],
        "physical_validation": False,
        "release_ready": False,
    }


def analyze_event_ledger(events: list[dict[str, Any]], component_ids: list[str],
                         contact_pair_ids: list[str]) -> dict[str, Any]:
    """Validate event semantics and count only explicitly identified wheel advancements."""
    if not isinstance(events, list):
        raise EscapementInterfaceError("event_ledger must be a list")
    seen_ids = set()
    previous_sequence = {}
    counts: dict[tuple[str, str], int] = {}
    wheel_deltas: dict[tuple[str, str, str], float] = {}
    for row in events:
        eid = _text(row.get("event_id"), "event_id")
        if eid in seen_ids:
            raise EscapementInterfaceError("event IDs must be unique")
        seen_ids.add(eid)
        cycle = _text(row.get("cycle_id"), f"{eid}.cycle_id")
        sequence = row.get("event_sequence")
        if isinstance(sequence, bool) or not isinstance(sequence, int) or sequence < 1:
            raise EscapementInterfaceError(f"{eid}.event_sequence must be a positive integer")
        key = (cycle, row.get("component_id"))
        if key in previous_sequence and sequence <= previous_sequence[key]:
            raise EscapementInterfaceError(f"{eid} event_sequence must increase within component and cycle")
        previous_sequence[key] = sequence
        component = _text(row.get("component_id"), f"{eid}.component_id")
        if component not in component_ids:
            raise EscapementInterfaceError(f"{eid} references undeclared component")
        event_type = row.get("event_type")
        if event_type not in EVENT_TYPES:
            raise EscapementInterfaceError(f"{eid}.event_type is unsupported")
        _text(row.get("trigger"), f"{eid}.trigger")
        _text(row.get("state_before"), f"{eid}.state_before")
        _text(row.get("state_after"), f"{eid}.state_after")
        _text(row.get("source_revision"), f"{eid}.source_revision")
        if row.get("contact_pair_id") is not None and row["contact_pair_id"] not in contact_pair_ids:
            raise EscapementInterfaceError(f"{eid} references undeclared contact pair")
        advances = row.get("advances_wheel")
        if not isinstance(advances, bool):
            raise EscapementInterfaceError(f"{eid}.advances_wheel must be boolean")
        if advances != (event_type == "wheel_advancement"):
            raise EscapementInterfaceError(f"{eid}: only wheel_advancement events may set advances_wheel=true")
        if advances:
            wheel = _text(row.get("wheel_component_id"), f"{eid}.wheel_component_id")
            if wheel not in component_ids:
                raise EscapementInterfaceError(f"{eid} references undeclared wheel component")
            before = _number(row.get("wheel_angle_before_deg_unwrapped"), f"{eid}.wheel_angle_before_deg_unwrapped")
            after = _number(row.get("wheel_angle_after_deg_unwrapped"), f"{eid}.wheel_angle_after_deg_unwrapped")
            delta = after - before
            if abs(delta) <= 1e-12:
                raise EscapementInterfaceError(f"{eid} wheel advancement must have non-zero angular displacement")
            counts[(cycle, wheel)] = counts.get((cycle, wheel), 0) + 1
            dkey = (cycle, wheel, "net")
            wheel_deltas[dkey] = wheel_deltas.get(dkey, 0.0) + delta
    return {
        "event_count": len(events),
        "advancement_event_counts": [
            {"cycle_id": cycle, "wheel_component_id": wheel, "advancement_event_count": count,
             "net_unwrapped_angular_advance_deg": wheel_deltas[(cycle, wheel, "net")]}
            for (cycle, wheel), count in sorted(counts.items())
        ],
        "warning": "Counts describe only supplied ledger records; no events-per-balance-cycle or per-revolution convention is inferred.",
        "physical_validation": False,
    }


def release_gate(register: dict[str, Any]) -> dict[str, Any]:
    """Return a hard no-release decision until design authority and all evidence gates close."""
    report = validate_register(register)
    blockers = list(report["unresolved_interfaces"])
    if not report["components"]:
        blockers.append("component_register_empty")
    if not report["contact_pair_count"]:
        blockers.append("contact_pair_register_empty")
    if not report["event_count"]:
        blockers.append("event_ledger_empty")
    if register["design_authority_status"] != "approved":
        blockers.append("architecture_not_approved")
    return {
        "release_ready": False,
        "blockers": blockers,
        "physical_validation": False,
        "statement": "Software schema validation is not engineering approval or physical verification.",
    }
