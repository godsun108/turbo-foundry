"""WP-97 traceable WP-96 CSV ingestion into the WP-27 energy model.

The adapter accepts only paired, VALID, MEASURED angle/torque channel records.
It verifies immutable native-file bytes, preserves loading/unloading branches,
requires externally approved operating-window references, and delegates
integration to existing WP-27 calculation functions.

No instrument, specimen, physical test, or operating limit is authorized.
"""
from __future__ import annotations

import csv
import hashlib
import io
from collections import defaultdict
from typing import Any

from c01_barrel_data_schema import (NUMERIC_FIELDS, SchemaError,
                                    validate_manifest, validate_records)
from c01_barrel_power import evaluate_usable_barrel_window, integrate_torque_angle


class IngestionError(ValueError):
    """Raised when WP-96 evidence cannot be safely handed to WP-27."""


def _text(value: Any, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise IngestionError(f"{name} is required")
    return value.strip()


def ingest_torque_angle_csv(
    native_raw_bytes: bytes,
    normalized_csv_bytes: bytes,
    *,
    raw_file_name: str,
    manifest: dict[str, Any],
    angle_channel_id: str,
    torque_channel_id: str,
    operating_windows: dict[str, dict[str, Any]],
    uncertainty_reference: str,
) -> dict[str, Any]:
    """Verify native bytes and derive WP-27 energy per measured branch.

    The normalized CSV uses two channel rows per sample index: an angle row
    (angle_rad populated, torque_nm blank) and a torque row (torque_nm
    populated, angle_rad blank). Pairing uses campaign, specimen, trial,
    direction, state, boundary and sample index. The native instrument bytes
    and normalized CSV are separate inputs and artifacts.
    """
    if not isinstance(native_raw_bytes, bytes) or not native_raw_bytes:
        raise IngestionError("native_raw_bytes must be non-empty immutable bytes")
    if not isinstance(normalized_csv_bytes, bytes) or not normalized_csv_bytes:
        raise IngestionError("normalized_csv_bytes must be non-empty UTF-8 bytes")
    raw_name = _text(raw_file_name, "raw_file_name")
    angle_id = _text(angle_channel_id, "angle_channel_id")
    torque_id = _text(torque_channel_id, "torque_channel_id")
    uncertainty_ref = _text(uncertainty_reference, "uncertainty_reference")
    if angle_id == torque_id:
        raise IngestionError("angle and torque channels must be distinct")
    if not isinstance(operating_windows, dict) or not operating_windows:
        raise IngestionError("operating_windows must be a non-empty mapping")

    try:
        manifest_summary = validate_manifest(manifest)
    except SchemaError as exc:
        raise IngestionError(f"WP-96 manifest validation failed: {exc}") from exc

    digest = hashlib.sha256(native_raw_bytes).hexdigest()
    matching_files = [f for f in manifest["raw_files"] if f["file_name"] == raw_name]
    if len(matching_files) != 1:
        raise IngestionError("raw file name must match exactly one manifest entry")
    if matching_files[0]["sha256"].lower() != digest:
        raise IngestionError("native raw-file SHA-256 does not match manifest bytes")

    channels = {c["channel_id"]: c for c in manifest["channels"]}
    if angle_id not in channels or torque_id not in channels:
        raise IngestionError("selected angle/torque channels must exist in manifest")
    angle_channel, torque_channel = channels[angle_id], channels[torque_id]
    if angle_channel.get("field") != "angle_rad" or angle_channel.get("unit") != "rad":
        raise IngestionError("angle channel must declare field=angle_rad and unit=rad")
    if torque_channel.get("field") != "torque_nm" or torque_channel.get("unit") != "N·m":
        raise IngestionError("torque channel must declare field=torque_nm and unit=N·m")
    if angle_channel.get("calibration_status") != "current":
        raise IngestionError("MEASURED angle channel requires current calibration status")
    if torque_channel.get("calibration_status") != "current":
        raise IngestionError("MEASURED torque channel requires current calibration status")

    try:
        csv_text = normalized_csv_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise IngestionError("normalized WP-95 CSV must be UTF-8") from exc
    from c01_barrel_data_schema import CSV_FIELDS
    reader = csv.DictReader(io.StringIO(csv_text))
    if tuple(reader.fieldnames or ()) != CSV_FIELDS:
        raise IngestionError("CSV header must exactly match WP-96 controlled field order")
    rows = list(reader)
    try:
        validation = validate_records(rows, manifest=manifest)
    except SchemaError as exc:
        raise IngestionError(f"WP-96 record validation failed: {exc}") from exc

    # CSV blank numeric cells are represented by empty strings, while the
    # normalized record contract uses None for an absent measurement.
    rows = [
        {**row, **{
            field: (None if row.get(field) is None or
                    (isinstance(row.get(field), str) and not row[field].strip())
                    else row[field])
            for field in NUMERIC_FIELDS
        }}
        for row in rows
    ]

    if any(str(row.get("source_file_sha256", "")).lower() != digest for row in rows):
        raise IngestionError("every normalized record source digest must match native raw bytes")

    pairs: dict[tuple[str, ...], dict[str, dict[str, Any]]] = defaultdict(dict)
    for row in rows:
        if row["value_status"] != "MEASURED" or row["quality_flag"] != "VALID":
            raise IngestionError("WP-27 handoff accepts only VALID MEASURED records")
        if row["direction"] not in {"LOADING", "UNLOADING"}:
            raise IngestionError("torque-angle branch direction must be LOADING or UNLOADING")
        if row["channel_id"] not in {angle_id, torque_id}:
            raise IngestionError("CSV contains a channel outside the selected angle/torque pair")
        if row["channel_id"] == angle_id:
            if row["angle_rad"] is None or row["torque_nm"] is not None:
                raise IngestionError("angle channel row must contain angle only")
        elif row["torque_nm"] is None or row["angle_rad"] is not None:
            raise IngestionError("torque channel row must contain torque only")
        key = (
            row["campaign_id"], row["specimen_id"], row["trial_id"],
            row["direction"], row["state_id"], row["boundary_id"],
            str(row["sample_index"]),
        )
        slot = pairs[key]
        if row["channel_id"] in slot:
            raise IngestionError(f"duplicate paired channel sample: {key}")
        slot[row["channel_id"]] = row

    grouped: dict[tuple[str, ...], list[dict[str, Any]]] = defaultdict(list)
    for key, slot in pairs.items():
        if set(slot) != {angle_id, torque_id}:
            raise IngestionError(f"unpaired angle/torque sample: {key}")
        angle_row, torque_row = slot[angle_id], slot[torque_id]
        if angle_row["timestamp_utc"] != torque_row["timestamp_utc"]:
            raise IngestionError(f"angle/torque timestamps are not synchronized: {key}")
        grouped[key[:6]].append({
            "sample_index": int(key[6]),
            "angle_rad": angle_row["angle_rad"],
            "torque_nm": torque_row["torque_nm"],
        })

    results = []
    for branch_key, samples in sorted(grouped.items()):
        campaign_id, specimen_id, trial_id, direction, state_id, boundary_id = branch_key
        samples.sort(key=lambda sample: sample["sample_index"])
        # The WP-27 work integral uses an ascending angular coordinate. Preserve
        # acquisition order in sample_index metadata, but sort the measured
        # quasi-static branch by its actual angle for integration. This handles
        # a decreasing-angle UNLOADING acquisition without changing values.
        curve = sorted(
            [{"angle_rad": s["angle_rad"], "torque_nm": s["torque_nm"]}
             for s in samples],
            key=lambda point: point["angle_rad"],
        )
        window_key = (
            f"{campaign_id}|{specimen_id}|{trial_id}|{direction}|{state_id}|{boundary_id}"
        )
        window = operating_windows.get(window_key)
        if not isinstance(window, dict):
            raise IngestionError(f"missing approved operating window for {window_key}")
        approval_ref = _text(window.get("approval_reference"),
                              f"{window_key}.approval_reference")
        try:
            integrated = integrate_torque_angle(curve)
            usable = evaluate_usable_barrel_window({
                "torque_angle_samples": curve,
                "operating_start_angle_rad": window.get("start_angle_rad"),
                "operating_end_angle_rad": window.get("end_angle_rad"),
            })
        except (TypeError, ValueError) as exc:
            raise IngestionError(f"WP-27 integration failed for {window_key}: {exc}") from exc
        results.append({
            "campaign_id": campaign_id, "specimen_id": specimen_id,
            "trial_id": trial_id, "direction": direction, "state_id": state_id,
            "boundary_id": boundary_id, "sample_count": len(samples),
            "sample_index_start": samples[0]["sample_index"],
            "sample_index_end": samples[-1]["sample_index"],
            "wp27_full_measured_branch": integrated,
            "wp27_approved_window": usable,
            "operating_window_approval_reference": approval_ref,
            "uncertainty_reference": uncertainty_ref,
            "uncertainty_calculated_by_adapter": False,
            "integration_order": "ascending_measured_angle_for_positive_work_integral",
            "acquisition_sample_index_order_preserved_in_source": True,
            "branch_is_loading_unloading_separate": True,
        })

    if not results:
        raise IngestionError("no complete torque-angle branches were found")
    return {
        "model": "steward.c01.wp97.measurement-ingestion.v1",
        "schema_version": manifest_summary["schema_version"],
        "raw_file_name": raw_name, "raw_file_sha256": digest,
        "raw_bytes_verified_against_manifest": True,
        "normalized_csv_sha256": hashlib.sha256(normalized_csv_bytes).hexdigest(),
        "record_validation": validation, "branch_count": len(results),
        "branches": results,
        "evidence_status": "CALCULATED_FROM_VALID_MEASURED_INPUTS",
        "human_approval_references_recorded_not_verified": True,
        "uncertainty_reference_recorded_not_calculated": True,
        "physical_measurement_truth_independently_verified": False,
        "physical_operating_limits_validated": False,
        "hardware_test_authorized": False,
        "movement_energy_sufficiency_proven": False,
        "reserve_duration_established": False,
    }
