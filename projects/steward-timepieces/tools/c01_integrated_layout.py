"""Integrated, evidence-gated STEWARD C-01 movement layout model.

This is a functional component/interface register with optional geometric
candidate data. No component coordinates, dimensions, materials or architecture
are invented. Geometry is evaluated only when complete explicit inputs exist.
"""
from __future__ import annotations

from typing import Any

try:
    from c01_layout_geometry import evaluate_component_clearances, evaluate_gear_mesh
except ImportError:  # package-style import
    from .c01_layout_geometry import evaluate_component_clearances, evaluate_gear_mesh


COMPONENTS = [
    ("barrel", "mainspring barrel and barrel arbor", "energy"),
    ("automatic_rotor", "oscillating automatic winding rotor", "winding"),
    ("winding_reverser", "automatic winding reversing/reduction works", "winding"),
    ("center_wheel", "going-train center wheel and arbor", "going_train"),
    ("third_wheel", "going-train third wheel and arbor", "going_train"),
    ("fourth_wheel", "going-train fourth wheel and seconds interface", "going_train"),
    ("escapement", "escape wheel and pallet assembly", "regulation"),
    ("balance", "balance, hairspring and shock protection envelope", "regulation"),
    ("motion_works", "motion works and setting interface", "time_display"),
    ("hour_minute_hands", "central hour and minute display stack", "time_display"),
    ("running_seconds", "continuous running-seconds display", "time_display"),
    ("chrono_drive", "chronograph drive take-off and reduction train", "chronograph"),
    ("chrono_clutch", "chronograph coupling/clutch candidate", "chronograph"),
    ("chrono_control", "start/stop/reset control mechanism", "chronograph"),
    ("chrono_brake", "chronograph seconds brake", "chronograph"),
    ("chrono_seconds", "central chronograph seconds arbor and hand", "chronograph"),
    ("chrono_30m", "30-minute elapsed-time totalizer", "chronograph"),
    ("chrono_12h", "12-hour elapsed-time totalizer", "chronograph"),
    ("chrono_reset", "heart cams, hammers and reset interfaces", "chronograph"),
    ("calendar_drive", "calendar drive and indexing works", "calendar"),
    ("weekday_display", "weekday disc/window and jumper interface", "calendar"),
    ("date_display", "day-of-month disc/window and jumper interface", "calendar"),
    ("month_indexing", "twelve-state month indexing mechanism; physical event source unresolved", "calendar"),
    ("month_display", "twelve-position month disc/ring and month-name window", "calendar"),
    ("month_corrector", "independent month correction control and safe-state interface", "calendar_control"),
    ("main_plate", "main plate structural and bearing datum", "structure"),
    ("bridges", "bridge and cock structural envelopes", "structure"),
    ("case_interface", "stem, casing supports, pushers and caseback envelope", "case"),
]

INTERFACES = [
    ("barrel", "center_wheel", "energy", "going-train input; exact wheel/pinion mesh TBD"),
    ("center_wheel", "third_wheel", "energy", "going-train mesh TBD"),
    ("third_wheel", "fourth_wheel", "energy", "going-train mesh TBD"),
    ("fourth_wheel", "escapement", "energy", "escape-wheel drive path; topology TBD"),
    ("automatic_rotor", "winding_reverser", "energy", "rotor input"),
    ("winding_reverser", "barrel", "energy", "winding output"),
    ("fourth_wheel", "running_seconds", "indication", "seconds display take-off TBD"),
    ("center_wheel", "motion_works", "indication", "motion-works input TBD"),
    ("motion_works", "hour_minute_hands", "indication", "central time display"),
    ("fourth_wheel", "chrono_drive", "candidate_energy", "candidate source only; no source selected"),
    ("chrono_drive", "chrono_clutch", "energy", "drive interface TBD"),
    ("chrono_control", "chrono_clutch", "control", "start/stop coupling command"),
    ("chrono_control", "chrono_brake", "control", "brake command"),
    ("chrono_clutch", "chrono_seconds", "energy", "central chronograph seconds output"),
    ("chrono_clutch", "chrono_30m", "energy", "30-minute totalizer drive interface TBD"),
    ("chrono_clutch", "chrono_12h", "energy", "12-hour totalizer drive interface TBD"),
    ("chrono_control", "chrono_reset", "control", "reset actuation"),
    ("chrono_reset", "chrono_seconds", "reset", "zero-return interface"),
    ("chrono_reset", "chrono_30m", "reset", "zero-return interface"),
    ("chrono_reset", "chrono_12h", "reset", "zero-return interface"),
    ("center_wheel", "calendar_drive", "candidate_energy", "calendar take-off TBD"),
    ("calendar_drive", "weekday_display", "indication", "weekday indexing interface TBD"),
    ("calendar_drive", "date_display", "indication", "date indexing interface TBD"),
    ("calendar_drive", "month_indexing", "candidate_event", "candidate month-boundary input only; verified physical source and phase unresolved"),
    ("month_indexing", "month_display", "indication", "one accepted index event advances one of twelve month states; physical geometry TBD"),
    ("case_interface", "month_corrector", "control", "external correction input; control location/travel/force TBD"),
    ("month_corrector", "month_indexing", "correction", "independent correction; safe mechanical permission state and interlock TBD"),
]

DISPLAY_ALTERNATIVES = {
    "A": {
        "description": "30-minute register at 12; 12-hour register at 6; running seconds at 9; weekday/date at 3.",
        "status": "candidate_not_selected",
    },
    "B": {
        "description": "30-minute register at 3; 12-hour register at 6; running seconds at 9; weekday/date at 12.",
        "status": "candidate_not_selected",
    },
    "C": {
        "description": "Registers at 12, 6 and 9; compact paired calendar near 12.",
        "status": "candidate_not_selected",
    },
}

COMMON_ENVELOPE_DISPLAY_CANDIDATES = {
    "D": {
        "description": "Inherited square-display topology with a reserved month-name zone; month aperture remains unlocated.",
        "status": "candidate_not_selected",
    },
    "E": {
        "description": "Upper calendar band for weekday, date and month; aperture and subdial clearances unverified.",
        "status": "candidate_not_selected",
    },
    "F": {
        "description": "Split calendar perimeter with month-window location deferred to common-envelope review.",
        "status": "candidate_not_selected",
    },
}

COMMON_ENVELOPE_DISPLAY_ZONES = {
    "D": {
        "hour_minute_hands": "center",
        "chrono_seconds": "center_coaxial",
        "chrono_30m": "upper_left",
        "chrono_12h": "lower_right",
        "running_seconds": "lower_left",
        "weekday_display": "upper_right_calendar_cluster",
        "date_display": "upper_right_calendar_cluster",
        "month_display": "upper_perimeter_reserved",
        "status": "normalized_concept_only",
    },
    "E": {
        "hour_minute_hands": "center",
        "chrono_seconds": "center_coaxial",
        "chrono_30m": "upper_left",
        "chrono_12h": "lower_right",
        "running_seconds": "lower_left",
        "weekday_display": "upper_calendar_band",
        "date_display": "upper_calendar_band",
        "month_display": "upper_calendar_band",
        "status": "normalized_concept_only",
    },
    "F": {
        "hour_minute_hands": "center",
        "chrono_seconds": "center_coaxial",
        "chrono_30m": "upper_left",
        "chrono_12h": "lower_right",
        "running_seconds": "lower_left",
        "weekday_display": "upper_right_calendar_cluster",
        "date_display": "upper_right_calendar_cluster",
        "month_display": "perimeter_zone_deferred",
        "status": "normalized_concept_only",
    },
}

CALENDAR_ARCHITECTURE_CANDIDATES = {
    "A": {
        "description": "Twelve-position month indicator with manually commanded monthly advance; low-complexity reference.",
        "role": "reference",
        "status": "candidate_not_selected",
    },
    "B": {
        "description": "Annual-calendar program controlling month lengths and month advance; preferred development challenger.",
        "role": "development_challenger",
        "status": "candidate_not_selected",
    },
    "C": {
        "description": "Perpetual-calendar program; bounded feasibility only, not a baseline development path.",
        "role": "bounded_feasibility",
        "status": "candidate_not_selected",
    },
}

COMMON_ENVELOPE_COMPARISON_CRITERIA = [
    {
        "id": "CR-01",
        "name": "Chronograph priority, readability and hand/register separation",
        "required_evidence": "Legibility review; hand sweep and scale separation; counter visibility; operating-state review",
    },
    {
        "id": "CR-02",
        "name": "Weekday, date and month legibility",
        "required_evidence": "Controlled aperture/character requirements; viewing assessment; indexing and display review",
    },
    {
        "id": "CR-03",
        "name": "Radial envelope clearance",
        "required_evidence": "Controlled dial/case perimeter and full component profiles with tolerance-aware clearance analysis",
    },
    {
        "id": "CR-04",
        "name": "Axial stack and Z clearance",
        "required_evidence": "Approved axial datum; component Z intervals; hand, rotor and swept-volume envelopes",
    },
    {
        "id": "CR-05",
        "name": "Calendar event correctness and month-boundary source",
        "required_evidence": "Explicit month transition source; state/event model; month-end and correction tests",
    },
    {
        "id": "CR-06",
        "name": "Correction safety and control access",
        "required_evidence": "Control axes/travel; safe-setting states; interlock, misuse and sealing review",
    },
    {
        "id": "CR-07",
        "name": "Energy and timekeeping impact",
        "required_evidence": "WP-28 measured loads and matched operating-state rate/torque evidence",
    },
    {
        "id": "CR-08",
        "name": "Structural support and bridge access",
        "required_evidence": "Bearing/support definition; stiffness/deflection analysis; fastener and tool access",
    },
    {
        "id": "CR-09",
        "name": "Serviceability and assembly sequence",
        "required_evidence": "Documented assembly/removal order; service paths; adjustment and replacement access",
    },
    {
        "id": "CR-10",
        "name": "Square-package fit and coherence",
        "required_evidence": "Controlled rounded-square envelope; corner-zone assessment; casing and sealing interfaces",
    },
]


def build_common_envelope_comparison() -> dict[str, Any]:
    """Return the six D/E/F × Calendar A/B comparisons without false scoring."""
    combinations = []
    for display_id in ("D", "E", "F"):
        for calendar_id in ("A", "B"):
            combinations.append({
                "id": f"{display_id}-{calendar_id}",
                "display_candidate": display_id,
                "calendar_candidate": calendar_id,
                "candidate_status": "candidate_not_selected",
                "evaluation_status": "not_evaluable_without_controlled_envelope",
                "criteria": [
                    {
                        **criterion,
                        "status": "not_evaluable",
                        "result": None,
                        "evidence_reference": None,
                    }
                    for criterion in COMMON_ENVELOPE_COMPARISON_CRITERIA
                ],
                "common_inputs_required": [
                    "approved dial opening and visible crystal aperture",
                    "controlled square case/plate perimeter and corner geometry",
                    "movement radial and axial limits with approved Z datum",
                    "hand-stack, register, window and calendar swept envelopes",
                    "stem, pusher and corrector axes and service paths",
                    "source-controlled component profiles and tolerance data",
                ],
                "decision": "no ranking or selection permitted until required evidence is reviewed",
            })
    return {
        "schema": "steward.c01.common-envelope-comparison.v1",
        "status": "evidence-gated comparison matrix; no candidate evaluated or selected",
        "combination_count": len(combinations),
        "criterion_count": len(COMMON_ENVELOPE_COMPARISON_CRITERIA),
        "scoring": "prohibited_until_controlled_geometry_and_evidence_exist",
        "combinations": combinations,
    }


PACKAGING_FAMILIES = [
    {
        "id": "horizontal_lateral",
        "description": "Chronograph works arranged predominantly in the main movement plane.",
        "status": "candidate_not_selected",
    },
    {
        "id": "vertical_coaxial",
        "description": "Selected chronograph elements share axes or occupy additional axial layers.",
        "status": "candidate_not_selected",
    },
    {
        "id": "hybrid_layered",
        "description": "Mixed planar and axial placement to balance footprint, stack height and service access.",
        "status": "candidate_not_selected",
    },
]


def build_baseline() -> dict[str, Any]:
    """Return functional baseline without fabricated physical placements."""
    return {
        "schema": "steward.c01.integrated-layout.v1",
        "status": "functional architecture baseline; physical layout not dimensioned",
        "coordinate_system": {
            "xy_origin": "movement/dial center",
            "positive_x": "3 o'clock",
            "positive_y": "12 o'clock",
            "units": "mm only when supplied from controlled geometry",
            "z_datum": "single controlled axial datum required; not yet assigned",
        },
        "components": [
            {"id": ident, "function": function, "zone": zone,
             "xy_mm": None, "envelope_radius_mm": None,
             "z_interval_mm": None, "evidence": "TBD", "source_revision": None}
            for ident, function, zone in COMPONENTS
        ],
        "interfaces": [
            {"from": source, "to": target, "type": kind, "definition": note}
            for source, target, kind, note in INTERFACES
        ],
        "display_alternatives": DISPLAY_ALTERNATIVES,
        "common_envelope_display_candidates": COMMON_ENVELOPE_DISPLAY_CANDIDATES,
        "common_envelope_display_zones": COMMON_ENVELOPE_DISPLAY_ZONES,
        "calendar_architecture_candidates": CALENDAR_ARCHITECTURE_CANDIDATES,
        "common_envelope_comparison": build_common_envelope_comparison(),
        "packaging_families": PACKAGING_FAMILIES,
        "display_inventory": [
            {"id": "DISP-01", "component": "hour_minute_hands", "function": "hours and minutes", "priority": "must"},
            {"id": "DISP-02", "component": "chrono_seconds", "function": "central chronograph seconds", "priority": "must"},
            {"id": "DISP-03", "component": "chrono_30m", "function": "30-minute chronograph totalizer", "priority": "must"},
            {"id": "DISP-04", "component": "chrono_12h", "function": "12-hour chronograph totalizer", "priority": "must"},
            {"id": "DISP-05", "component": "running_seconds", "function": "continuous running seconds", "priority": "desired"},
            {"id": "DISP-06", "component": "weekday_display", "function": "weekday", "priority": "must"},
            {"id": "DISP-07", "component": "date_display", "function": "day of month 1-31", "priority": "must"},
            {"id": "DISP-08", "component": "month_display", "function": "twelve-position month name", "priority": "must"},
        ],
        "open_decisions": [
            "chronograph take-off: fourth-wheel/seconds arbor or dedicated drive",
            "clutch: vertical friction or horizontal/lateral coupling",
            "control: column wheel or cam/lever",
            "30-minute and 12-hour totalizers: continuous or jumping",
            "legacy dial arrangement A/B/C remains a source-study alternative; WP-68 common-envelope layouts D/E/F are the current comparison set",
            "month indexing architecture: manual monthly correction reference versus annual-program challenger; no selection",
            "month boundary event source and phase: unresolved; a generic 31-day date-wheel rollover is not sufficient",
            "month display form: disc versus ring; aperture and label geometry TBD",
            "month correction control and safe-setting interlock: TBD",
            "case/movement envelope, axial datum and plate/bridge split",
        ],
    }


def validate_interfaces(components: list[dict[str, Any]],
                        interfaces: list[dict[str, Any]]) -> dict[str, Any]:
    ids = [item.get("id") for item in components]
    if any(not isinstance(value, str) or not value for value in ids):
        raise ValueError("every component requires a non-empty id")
    if len(ids) != len(set(ids)):
        raise ValueError("component ids must be unique")
    known = set(ids)
    seen = set()
    for index, edge in enumerate(interfaces):
        source, target = edge.get("from"), edge.get("to")
        if source not in known or target not in known:
            raise ValueError(f"interface {index} references an unknown component")
        if source == target:
            raise ValueError(f"interface {index} cannot connect a component to itself")
        key = (source, target, edge.get("type"))
        if key in seen:
            raise ValueError("duplicate interface")
        seen.add(key)
    return {
        "component_count": len(ids),
        "interface_count": len(interfaces),
        "all_interface_endpoints_resolve": True,
        "functional_graph_only": True,
    }


def evaluate_candidate(data: dict[str, Any]) -> dict[str, Any]:
    """Evaluate a proposed integrated register; incomplete geometry is not evaluable."""
    components = data.get("components")
    interfaces = data.get("interfaces")
    if not isinstance(components, list) or not components:
        raise ValueError("components must be a non-empty list")
    if not isinstance(interfaces, list):
        raise ValueError("interfaces must be a list")
    graph = validate_interfaces(components, interfaces)
    required_ids = {item[0] for item in COMPONENTS}
    supplied_ids = {item["id"] for item in components}
    missing_roles = sorted(required_ids - supplied_ids)

    geometric = []
    incomplete = []
    for item in components:
        keys = ("x_mm", "y_mm", "envelope_radius_mm", "z_min_mm", "z_max_mm", "layer")
        if all(key in item and item[key] is not None for key in keys):
            geometric.append({
                "id": item["id"], "x_mm": item["x_mm"], "y_mm": item["y_mm"],
                "envelope_radius_mm": item["envelope_radius_mm"],
                "z_min_mm": item["z_min_mm"], "z_max_mm": item["z_max_mm"],
                "layer": item["layer"],
            })
        else:
            incomplete.append(item["id"])

    geometry = evaluate_component_clearances(geometric) if geometric else None
    meshes = [evaluate_gear_mesh(mesh) for mesh in data.get("gear_meshes", [])]
    register_complete = not missing_roles
    geometry_complete = not incomplete
    return {
        "schema": "steward.c01.integrated-layout-evaluation.v1",
        "candidate_id": data.get("candidate_id", "unnamed_candidate"),
        "functional_graph": graph,
        "missing_required_component_ids": missing_roles,
        "components_missing_geometry": sorted(incomplete),
        "geometric_component_count": len(geometric),
        "component_clearance_evaluation": geometry,
        "gear_mesh_evaluations": meshes,
        "geometry_status": "evaluated_subset_only" if geometry else "not_evaluable",
        "completeness_status": "complete_register" if register_complete else "incomplete_register",
        "geometry_input_status": "complete" if geometry_complete else "incomplete",
        "overall_fit_status": "not_certified",
        "interference_detected_in_evaluated_subset": (
            geometry["has_envelope_interference"] if geometry else None
        ),
        "limitations": [
            "Only supplied component envelopes and axial intervals are evaluated.",
            "Missing geometry is not interpreted as clearance or successful fit.",
            "Gear mesh checks require explicit tooth counts, module, XY centers and tolerance.",
            "No swept motion, detailed tooth profiles, tolerance stack, deflection or assembly simulation.",
            "Functional interfaces are not assertions of literal shaft adjacency or selected power topology.",
        ],
    }
