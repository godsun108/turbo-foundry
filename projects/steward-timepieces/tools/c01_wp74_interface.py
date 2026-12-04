"""Schema and reference validation for the STEWARD C-01 WP-74 P0 register.

This validates register structure only. It does not validate watch geometry,
mechanical feasibility, CAD clearance, energy, or manufacturing readiness.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


REQUIRED_COMPONENT_FIELDS = {
    "id", "role", "geometry_status", "xy_center_mm",
    "z_min_mm", "z_max_mm", "material", "source_ref",
}
REQUIRED_INTERFACE_FIELDS = {
    "id", "from", "to", "function", "transmitted_quantity",
    "status", "geometry_status", "datum_ref", "source_ref", "verification",
}


def load_register(path: str | Path) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError("register root must be an object")
    return data


def validate_register(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if data.get("schema_version") != "1.0":
        errors.append("schema_version must be '1.0'")
    if data.get("document_id") != "C01-WP-74":
        errors.append("document_id must be 'C01-WP-74'")

    coordinate = data.get("coordinate_convention")
    if not isinstance(coordinate, dict):
        errors.append("coordinate_convention must be an object")
    else:
        if coordinate.get("xy_unit") != "mm" or coordinate.get("z_unit") != "mm":
            errors.append("coordinate units must be millimetres")
        if coordinate.get("physical_scale_established") is not False:
            errors.append("initial baseline must not claim physical scale is established")

    components = data.get("components")
    if not isinstance(components, list) or not components:
        errors.append("components must be a non-empty list")
        components = []
    component_ids: set[str] = set()
    for index, component in enumerate(components):
        if not isinstance(component, dict):
            errors.append(f"component {index} must be an object")
            continue
        missing = REQUIRED_COMPONENT_FIELDS - component.keys()
        if missing:
            errors.append(f"component {index} missing fields: {', '.join(sorted(missing))}")
        component_id = component.get("id")
        if not isinstance(component_id, str) or not component_id.strip():
            errors.append(f"component {index} has invalid id")
        elif component_id in component_ids:
            errors.append(f"duplicate component id: {component_id}")
        else:
            component_ids.add(component_id)
        if component.get("geometry_status") == "released":
            if component.get("xy_center_mm") is None or component.get("z_min_mm") is None or component.get("z_max_mm") is None:
                errors.append(f"{component_id}: released geometry requires XY and Z dimensions")
        z_min, z_max = component.get("z_min_mm"), component.get("z_max_mm")
        if z_min is not None and z_max is not None and z_min >= z_max:
            errors.append(f"{component_id}: z_min_mm must be less than z_max_mm")

    interfaces = data.get("interfaces")
    if not isinstance(interfaces, list) or not interfaces:
        errors.append("interfaces must be a non-empty list")
        interfaces = []
    interface_ids: set[str] = set()
    for index, interface in enumerate(interfaces):
        if not isinstance(interface, dict):
            errors.append(f"interface {index} must be an object")
            continue
        missing = REQUIRED_INTERFACE_FIELDS - interface.keys()
        if missing:
            errors.append(f"interface {index} missing fields: {', '.join(sorted(missing))}")
        interface_id = interface.get("id")
        if not isinstance(interface_id, str) or not interface_id.strip():
            errors.append(f"interface {index} has invalid id")
        elif interface_id in interface_ids:
            errors.append(f"duplicate interface id: {interface_id}")
        else:
            interface_ids.add(interface_id)
        if interface.get("from") not in component_ids:
            errors.append(f"{interface_id}: unknown source component {interface.get('from')}")
        if interface.get("to") not in component_ids:
            errors.append(f"{interface_id}: unknown target component {interface.get('to')}")
        if interface.get("from") == interface.get("to"):
            errors.append(f"{interface_id}: self-interface is not allowed")
        if interface.get("status") not in {"candidate", "open", "released"}:
            errors.append(f"{interface_id}: invalid status")
        if interface.get("status") == "released":
            if not interface.get("datum_ref") or not interface.get("source_ref"):
                errors.append(f"{interface_id}: released interface requires datum_ref and source_ref")
            if interface.get("geometry_status") != "released":
                errors.append(f"{interface_id}: released interface requires released geometry")

    flags = data.get("release_flags")
    if not isinstance(flags, dict):
        errors.append("release_flags must be an object")
    else:
        for key in (
            "dimensioned_geometry_released",
            "cad_assembly_validated",
            "three_dimensional_clearance_validated",
            "prototype_drawings_released",
            "manufacturing_release",
        ):
            if flags.get(key) is not False:
                errors.append(f"{key} must remain false in the initial baseline")

    return errors


def validate_file(path: str | Path) -> dict[str, Any]:
    data = load_register(path)
    errors = validate_register(data)
    return {
        "model": "steward.c01.wp74.interface-register.v1",
        "valid": not errors,
        "component_count": len(data.get("components", [])),
        "interface_count": len(data.get("interfaces", [])),
        "errors": errors,
        "mechanical_validation": False,
    }
