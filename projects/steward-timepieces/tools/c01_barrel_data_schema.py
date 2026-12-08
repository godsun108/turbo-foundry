"""WP-96 normalized C-01 barrel measurement data schema and validation.

Standard-library-only validation. It validates records and provenance; it
does not certify instruments, authorize testing, or infer physical behavior.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import math
from datetime import datetime
from typing import Any, Iterable

SCHEMA_VERSION = "steward.c01.barrel-measurement.v1"
CSV_FIELDS = (
    "campaign_id", "specimen_id", "trial_id", "channel_id",
    "timestamp_utc", "sample_index", "angle_rad", "torque_nm",
    "speed_rad_s", "temperature_c", "direction", "state_id",
    "boundary_id", "value_status", "quality_flag", "source_file_sha256",
)
STATUSES = {"MEASURED", "SUPPLIER", "ASSUMED", "CALCULATED"}
DIRECTIONS = {"LOADING", "UNLOADING", "FORWARD", "REVERSE", "STATIONARY", "NOT_APPLICABLE"}
QUALITY_FLAGS = {"VALID", "CLIPPED", "MISSING", "SUSPECT", "EXCLUDED"}
NUMERIC_FIELDS = ("angle_rad", "torque_nm", "speed_rad_s", "temperature_c")
UNIT_BY_FIELD = {
    "angle_rad": "rad", "torque_nm": "N·m",
    "speed_rad_s": "rad/s", "temperature_c": "°C",
}

class SchemaError(ValueError):
    """Raised when a measurement record violates the controlled schema."""

def _required_text(value: Any, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise SchemaError(f"{name} is required and must be non-empty text")
    return value.strip()

def _finite_number(value: Any, name: str) -> float:
    if isinstance(value, bool):
        raise SchemaError(f"{name} must be a finite number")
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise SchemaError(f"{name} must be a finite number") from exc
    if not math.isfinite(number):
        raise SchemaError(f"{name} must be a finite number")
    return number

def _utc_timestamp(value: Any, name: str) -> datetime:
    raw = _required_text(value, name)
    try:
        parsed = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    except ValueError as exc:
        raise SchemaError(f"{name} must be ISO-8601") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise SchemaError(f"{name} must include an explicit UTC offset")
    if parsed.utcoffset().total_seconds() != 0:
        raise SchemaError(f"{name} must be normalized to UTC (Z or +00:00)")
    return parsed

def sha256_text(content: str) -> str:
    if not isinstance(content, str):
        raise SchemaError("content must be text")
    return hashlib.sha256(content.encode("utf-8")).hexdigest()

def validate_manifest(manifest: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(manifest, dict):
        raise SchemaError("manifest must be an object")
    if manifest.get("schema_version") != SCHEMA_VERSION:
        raise SchemaError(f"schema_version must equal {SCHEMA_VERSION}")
    for field in (
        "campaign_id", "specimen_id", "movement_revision", "fixture_revision",
        "procedure_revision", "operator", "created_utc", "timebase_id",
        "boundary_id", "sign_convention", "processing_version",
    ):
        _required_text(manifest.get(field), field)
    _utc_timestamp(manifest["created_utc"], "created_utc")
    channels = manifest.get("channels")
    if not isinstance(channels, list) or not channels:
        raise SchemaError("channels must be a non-empty list")
    channel_ids = []
    for index, channel in enumerate(channels):
        if not isinstance(channel, dict):
            raise SchemaError(f"channels[{index}] must be an object")
        for field in ("channel_id", "measurand", "unit", "instrument_id",
                      "calibration_record_id", "calibration_status",
                      "evidence_id", "source_revision"):
            _required_text(channel.get(field), f"channels[{index}].{field}")
        if channel["calibration_status"] not in {"current", "expired", "unknown", "not_applicable"}:
            raise SchemaError(f"channels[{index}].calibration_status is invalid")
        channel_ids.append(channel["channel_id"])
    if len(channel_ids) != len(set(channel_ids)):
        raise SchemaError("manifest channel IDs must be unique")
    raw_files = manifest.get("raw_files")
    if not isinstance(raw_files, list) or not raw_files:
        raise SchemaError("raw_files must be a non-empty list")
    raw_names = []
    for index, item in enumerate(raw_files):
        if not isinstance(item, dict):
            raise SchemaError(f"raw_files[{index}] must be an object")
        name = _required_text(item.get("file_name"), f"raw_files[{index}].file_name")
        raw_names.append(name)
        digest = _required_text(item.get("sha256"), f"raw_files[{index}].sha256")
        if len(digest) != 64 or any(c not in "0123456789abcdefABCDEF" for c in digest):
            raise SchemaError(f"raw_files[{index}].sha256 must be a 64-character hex digest")
    if len(raw_names) != len(set(raw_names)):
        raise SchemaError("raw file names must be unique")
    return {
        "schema_version": SCHEMA_VERSION,
        "campaign_id": manifest["campaign_id"],
        "specimen_id": manifest["specimen_id"],
        "channel_count": len(channels),
        "raw_file_count": len(raw_files),
        "manifest_valid": True,
        "hardware_test_authorized": False,
    }

def validate_record(row: dict[str, Any], *, manifest: dict[str, Any] | None = None) -> dict[str, Any]:
    if not isinstance(row, dict):
        raise SchemaError("record must be an object")
    missing = [field for field in CSV_FIELDS if field not in row]
    if missing:
        raise SchemaError(f"missing CSV fields: {', '.join(missing)}")
    normalized = {}
    for field in ("campaign_id", "specimen_id", "trial_id", "channel_id",
                  "direction", "state_id", "boundary_id", "value_status",
                  "quality_flag", "source_file_sha256"):
        normalized[field] = _required_text(row[field], field)
    normalized["timestamp_utc"] = _utc_timestamp(row["timestamp_utc"], "timestamp_utc")
    try:
        index = int(row["sample_index"])
    except (TypeError, ValueError) as exc:
        raise SchemaError("sample_index must be a non-negative integer") from exc
    if isinstance(row["sample_index"], bool) or str(index) != str(row["sample_index"]).strip() or index < 0:
        raise SchemaError("sample_index must be a non-negative integer")
    normalized["sample_index"] = index
    for field in NUMERIC_FIELDS:
        value = row[field]
        normalized[field] = None if value is None or (isinstance(value, str) and not value.strip()) else _finite_number(value, field)
    if normalized["direction"] not in DIRECTIONS:
        raise SchemaError("direction is not an allowed controlled value")
    if normalized["value_status"] not in STATUSES:
        raise SchemaError("value_status is invalid")
    if normalized["quality_flag"] not in QUALITY_FLAGS:
        raise SchemaError("quality_flag is invalid")
    digest = normalized["source_file_sha256"]
    if len(digest) != 64 or any(c not in "0123456789abcdefABCDEF" for c in digest):
        raise SchemaError("source_file_sha256 must be a 64-character hex digest")
    if normalized["quality_flag"] == "VALID" and all(normalized[f] is None for f in NUMERIC_FIELDS):
        raise SchemaError("VALID record must contain at least one numeric measurement")
    if manifest is not None:
        if normalized["campaign_id"] != manifest["campaign_id"]:
            raise SchemaError("record campaign_id does not match manifest")
        if normalized["specimen_id"] != manifest["specimen_id"]:
            raise SchemaError("record specimen_id does not match manifest")
        channels = {c["channel_id"]: c for c in manifest["channels"]}
        channel = channels.get(normalized["channel_id"])
        if channel is None:
            raise SchemaError("record channel_id is absent from manifest")
        if normalized["boundary_id"] != manifest["boundary_id"]:
            raise SchemaError("record boundary_id does not match manifest")
        expected_field = channel.get("field")
        if expected_field in UNIT_BY_FIELD and channel["unit"] != UNIT_BY_FIELD[expected_field]:
            raise SchemaError(f"channel {expected_field} must use unit {UNIT_BY_FIELD[expected_field]}")
        if normalized["value_status"] == "MEASURED" and channel["calibration_status"] != "current":
            raise SchemaError("MEASURED record requires current channel calibration status")
    return normalized

def validate_records(rows: Iterable[dict[str, Any]], *, manifest: dict[str, Any] | None = None) -> dict[str, Any]:
    validated = []
    unique = set()
    previous_by_series: dict[tuple[str, str, str], tuple[datetime, int]] = {}
    for row_number, row in enumerate(rows, start=1):
        record = validate_record(row, manifest=manifest)
        key = (record["campaign_id"], record["specimen_id"], record["trial_id"],
               record["channel_id"], record["sample_index"])
        if key in unique:
            raise SchemaError(f"duplicate trial/channel/sample identity at row {row_number}")
        unique.add(key)
        series = (record["campaign_id"], record["specimen_id"], record["trial_id"], record["channel_id"])
        current = (record["timestamp_utc"], record["sample_index"])
        previous = previous_by_series.get(series)
        if previous is not None and (current[0] <= previous[0] or current[1] <= previous[1]):
            raise SchemaError(f"timestamps and sample indices must strictly increase in series {series}")
        previous_by_series[series] = current
        validated.append(record)
    if not validated:
        raise SchemaError("at least one data record is required")
    return {
        "schema_version": SCHEMA_VERSION,
        "record_count": len(validated),
        "campaign_ids": sorted({r["campaign_id"] for r in validated}),
        "specimen_ids": sorted({r["specimen_id"] for r in validated}),
        "trial_count": len({r["trial_id"] for r in validated}),
        "channel_count": len({r["channel_id"] for r in validated}),
        "records_valid": True,
        "physical_measurement_claimed": any(r["value_status"] == "MEASURED" for r in validated),
        "hardware_test_authorized": False,
    }

def parse_csv(text: str, *, manifest: dict[str, Any] | None = None) -> dict[str, Any]:
    if not isinstance(text, str):
        raise SchemaError("CSV input must be text")
    reader = csv.DictReader(io.StringIO(text))
    if tuple(reader.fieldnames or ()) != CSV_FIELDS:
        raise SchemaError("CSV header must exactly match the controlled WP-95 field order")
    return validate_records(reader, manifest=manifest)

def canonical_json(value: Any) -> str:
    """Stable serialization for manifests and derived validation reports."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
