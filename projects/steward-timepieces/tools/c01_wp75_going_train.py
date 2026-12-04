"""WP-75 structural validation for the C-01 P0 going-train graph.

This validates record integrity and evidence boundaries only. It is not a
kinematic solver, gear-mesh analysis, energy model, or mechanical validation.
"""
from __future__ import annotations

import json
from pathlib import Path


class GoingTrainError(ValueError):
    """Raised when a WP-75 graph violates its schema or release boundary."""


VALID_EDGE_STATUSES = {"functional_open", "takeoff_unassigned", "ratio_candidate", "ratio_closed"}
VALID_RELATIONSHIPS = {"mechanical_drive", "escapement_interaction", "oscillator_interaction", "indication_branch", "complication_branch"}
RELEASE_FLAGS = (
    "kinematic_ratios_closed",
    "barrel_torque_angle_measured",
    "escapement_architecture_selected",
    "physical_geometry_released",
    "cad_assembly_validated",
    "three_dimensional_clearance_validated",
    "manufacturing_release",
)


def validate_graph(data: dict) -> list[str]:
    if not isinstance(data, dict):
        raise GoingTrainError("graph must be an object")
    if data.get("schema_version") != "1.0" or data.get("document_id") != "C01-WP-75":
        raise GoingTrainError("unsupported schema or document_id")

    target = data.get("oscillator_target")
    if not isinstance(target, dict):
        raise GoingTrainError("oscillator_target must be an object")
    if target.get("frequency_hz") != 4:
        raise GoingTrainError("WP-09 4 Hz project target must remain explicit")
    if target.get("full_oscillation_period_s") != 0.25 or target.get("beat_frequency_hz") != 8 or target.get("beat_interval_s") != 0.125:
        raise GoingTrainError("derived oscillator target values are inconsistent")
    if target.get("status") != "project_target_derived_values_not_measured":
        raise GoingTrainError("oscillator target must not be represented as measured")

    nodes = data.get("nodes")
    edges = data.get("edges")
    if not isinstance(nodes, list) or not nodes:
        raise GoingTrainError("nodes must be a non-empty list")
    if not isinstance(edges, list) or not edges:
        raise GoingTrainError("edges must be a non-empty list")

    node_ids = [node.get("id") for node in nodes if isinstance(node, dict)]
    if len(node_ids) != len(nodes) or any(not isinstance(value, str) or not value for value in node_ids):
        raise GoingTrainError("every node requires a non-empty id")
    if len(node_ids) != len(set(node_ids)):
        raise GoingTrainError("node ids must be unique")

    edge_ids = []
    for edge in edges:
        if not isinstance(edge, dict):
            raise GoingTrainError("each edge must be an object")
        edge_id = edge.get("id")
        if not isinstance(edge_id, str) or not edge_id:
            raise GoingTrainError("each edge requires a non-empty id")
        edge_ids.append(edge_id)
        if edge.get("from") not in node_ids or edge.get("to") not in node_ids:
            raise GoingTrainError(f"edge {edge_id} references an unknown node")
        if edge.get("from") == edge.get("to"):
            raise GoingTrainError(f"edge {edge_id} cannot connect a node to itself")
        if edge.get("status") not in VALID_EDGE_STATUSES:
            raise GoingTrainError(f"edge {edge_id} has an invalid status")
        if edge.get("relationship") not in VALID_RELATIONSHIPS:
            raise GoingTrainError(f"edge {edge_id} has an invalid relationship")
        if not isinstance(edge.get("function"), str) or not edge["function"]:
            raise GoingTrainError(f"edge {edge_id} requires a function")
        if not isinstance(edge.get("source_ref"), str) or not edge["source_ref"]:
            raise GoingTrainError(f"edge {edge_id} requires source provenance")

        ratio = edge.get("ratio")
        tooth_counts = edge.get("tooth_counts")
        center_distance = edge.get("center_distance_mm")
        if edge["status"] in {"functional_open", "takeoff_unassigned"}:
            if ratio is not None or tooth_counts is not None or center_distance is not None:
                raise GoingTrainError(f"open edge {edge_id} cannot contain unapproved geometry or ratio data")
        elif edge["status"] in {"ratio_candidate", "ratio_closed"}:
            if not isinstance(ratio, dict):
                raise GoingTrainError(f"ratio edge {edge_id} requires an explicit rational ratio")
            numerator, denominator = ratio.get("numerator"), ratio.get("denominator")
            if any(isinstance(v, bool) or not isinstance(v, int) or v <= 0 for v in (numerator, denominator)):
                raise GoingTrainError(f"ratio edge {edge_id} requires positive integer numerator and denominator")
            if not isinstance(tooth_counts, list) or len(tooth_counts) != 2:
                raise GoingTrainError(f"ratio edge {edge_id} requires two tooth counts")
            if any(isinstance(v, bool) or not isinstance(v, int) or v < 6 for v in tooth_counts):
                raise GoingTrainError(f"ratio edge {edge_id} has invalid tooth counts")
            if numerator * tooth_counts[1] != denominator * tooth_counts[0]:
                raise GoingTrainError(f"ratio edge {edge_id} does not match driver/driven tooth counts")

    if len(edge_ids) != len(set(edge_ids)):
        raise GoingTrainError("edge ids must be unique")

    flags = data.get("release_flags")
    if not isinstance(flags, dict):
        raise GoingTrainError("release_flags must be an object")
    for key in RELEASE_FLAGS:
        if flags.get(key) is not False:
            raise GoingTrainError(f"{key} must remain false in this open baseline")
    if flags.get("functional_topology_recorded") is not True:
        raise GoingTrainError("functional_topology_recorded must be true")

    return [
        "schema_valid",
        "node_and_edge_references_valid",
        "open_geometry_and_ratio_boundaries_preserved",
        "mechanical_validation_not_performed",
    ]


def validate_file(path: str | Path) -> list[str]:
    with Path(path).open("r", encoding="utf-8") as stream:
        return validate_graph(json.load(stream))


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    print(json.dumps({"valid": True, "checks": validate_file(args.path)}, indent=2))
