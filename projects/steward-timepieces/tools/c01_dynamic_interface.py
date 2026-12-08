"""WP-98 time-resolved measured torque/speed handoff to WP-28."""
from __future__ import annotations
import hashlib
import math
from typing import Any
from c01_escapement_power import evaluate_interface_power

class DynamicInterfaceError(ValueError):
    """Invalid or incomplete dynamic interface evidence."""

def _text(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise DynamicInterfaceError(f"{field} must be a non-empty string")
    return value.strip()

def _number(value: Any, field: str, *, positive: bool = False,
            nonnegative: bool = False) -> float:
    if isinstance(value, bool):
        raise DynamicInterfaceError(f"{field} must be numeric, not boolean")
    try:
        result = float(value)
    except (TypeError, ValueError) as exc:
        raise DynamicInterfaceError(f"{field} must be numeric") from exc
    if not math.isfinite(result):
        raise DynamicInterfaceError(f"{field} must be finite")
    if positive and result <= 0:
        raise DynamicInterfaceError(f"{field} must be positive")
    if nonnegative and result < 0:
        raise DynamicInterfaceError(f"{field} must be non-negative")
    return result

def evaluate_dynamic_interface(native_raw_bytes: bytes, dataset: dict[str, Any],
                               *, raw_file_name: str) -> dict[str, Any]:
    """Verify native source bytes, validate synchronized channels, and call WP-28."""
    if not isinstance(native_raw_bytes, bytes) or not native_raw_bytes:
        raise DynamicInterfaceError("native_raw_bytes must be non-empty bytes")
    if not isinstance(dataset, dict):
        raise DynamicInterfaceError("dataset must be a mapping")
    fields = ("schema_version", "campaign_id", "movement_revision",
              "test_configuration_revision", "trial_id", "interface_id",
              "boundary_id", "timebase_id", "reserve_state_id",
              "raw_file_sha256", "speed_tolerance_approval_reference")
    meta = {field: _text(dataset.get(field), field) for field in fields}
    if meta["schema_version"] != "steward.c01.wp98.dynamic-interface.v1":
        raise DynamicInterfaceError("unsupported WP-98 schema_version")
    if _text(raw_file_name, "raw_file_name") != _text(
        dataset.get("raw_file_name"), "dataset.raw_file_name"
    ):
        raise DynamicInterfaceError("raw_file_name does not match dataset identity")
    digest = hashlib.sha256(native_raw_bytes).hexdigest()
    if meta["raw_file_sha256"].lower() != digest:
        raise DynamicInterfaceError("native raw-file SHA-256 does not match dataset")

    reserve_fraction = _number(dataset.get("reserve_state_fraction"),
                               "reserve_state_fraction")
    if not 0 <= reserve_fraction <= 1:
        raise DynamicInterfaceError("reserve_state_fraction must be within [0, 1]")
    speed_tolerance = _number(dataset.get("speed_match_tolerance_fraction"),
                              "speed_match_tolerance_fraction", nonnegative=True)

    expected = {
        "supplied_torque": ("torque_nm", "N·m"),
        "supplied_speed": ("speed_rad_s", "rad/s"),
        "required_torque": ("torque_nm", "N·m"),
        "required_speed": ("speed_rad_s", "rad/s"),
    }
    channels = dataset.get("channels")
    if not isinstance(channels, dict):
        raise DynamicInterfaceError("channels must be a mapping")
    for name, (field, unit) in expected.items():
        channel = channels.get(name)
        if not isinstance(channel, dict):
            raise DynamicInterfaceError(f"missing channel definition: {name}")
        _text(channel.get("channel_id"), f"channels.{name}.channel_id")
        _text(channel.get("calibration_record_id"),
              f"channels.{name}.calibration_record_id")
        if channel.get("field") != field or channel.get("unit") != unit:
            raise DynamicInterfaceError(f"{name} must declare {field} in {unit}")
        if channel.get("calibration_status") != "current":
            raise DynamicInterfaceError(f"{name} requires current calibration status")
    ids = [channels[name]["channel_id"] for name in expected]
    if len(ids) != len(set(ids)):
        raise DynamicInterfaceError("the four interface channels must be distinct")

    samples = dataset.get("samples")
    if not isinstance(samples, list) or len(samples) < 2:
        raise DynamicInterfaceError("at least two synchronized samples are required")
    wp28_samples, normalized = [], []
    previous_time = previous_index = None
    for position, sample in enumerate(samples):
        if not isinstance(sample, dict):
            raise DynamicInterfaceError(f"samples[{position}] must be a mapping")
        index = sample.get("sample_index")
        if isinstance(index, bool) or not isinstance(index, int) or index < 0:
            raise DynamicInterfaceError(f"samples[{position}].sample_index must be a non-negative integer")
        timestamp = _number(sample.get("timestamp_s"),
                            f"samples[{position}].timestamp_s", nonnegative=True)
        if previous_time is not None and timestamp <= previous_time:
            raise DynamicInterfaceError("timestamp_s must be strictly increasing")
        if previous_index is not None and index <= previous_index:
            raise DynamicInterfaceError("sample_index must be strictly increasing")
        previous_time, previous_index = timestamp, index
        st = _number(sample.get("supplied_torque_nm"), "supplied_torque_nm", nonnegative=True)
        ss = _number(sample.get("supplied_speed_rad_s"), "supplied_speed_rad_s", positive=True)
        rt = _number(sample.get("required_torque_nm"), "required_torque_nm", nonnegative=True)
        rs = _number(sample.get("required_speed_rad_s"), "required_speed_rad_s", positive=True)
        state_id = f"{meta['reserve_state_id']}:{index}"
        wp28_samples.append({
            "state_id": state_id, "reserve_state_fraction": reserve_fraction,
            "supplied_torque_nm": st, "supplied_speed_rad_s": ss,
            "required_torque_nm": rt, "required_speed_rad_s": rs,
        })
        normalized.append({
            "sample_index": index, "timestamp_s": timestamp, "state_id": state_id,
            "supplied_torque_nm": st, "supplied_speed_rad_s": ss,
            "required_torque_nm": rt, "required_speed_rad_s": rs,
            "supplied_ideal_shaft_power_w": st * ss,
            "required_ideal_shaft_power_w": rt * rs,
        })
    try:
        wp28 = evaluate_interface_power({
            "boundary_id": meta["boundary_id"],
            "speed_match_tolerance_fraction": speed_tolerance,
            "samples": wp28_samples,
        })
    except (TypeError, ValueError) as exc:
        raise DynamicInterfaceError(f"WP-28 interface evaluation failed: {exc}") from exc

    supplied_energy = required_energy = 0.0
    for left, right in zip(normalized, normalized[1:]):
        dt = right["timestamp_s"] - left["timestamp_s"]
        supplied_energy += 0.5 * (left["supplied_ideal_shaft_power_w"] +
                                   right["supplied_ideal_shaft_power_w"]) * dt
        required_energy += 0.5 * (left["required_ideal_shaft_power_w"] +
                                   right["required_ideal_shaft_power_w"]) * dt
    return {
        "model": "steward.c01.wp98.dynamic-interface.v1",
        **meta, "raw_file_name": raw_file_name, "raw_file_sha256": digest,
        "native_raw_bytes_verified": True,
        "reserve_state_fraction": reserve_fraction,
        "speed_match_tolerance_fraction": speed_tolerance,
        "sample_count": len(normalized),
        "time_start_s": normalized[0]["timestamp_s"],
        "time_end_s": normalized[-1]["timestamp_s"],
        "measured_interval_s": normalized[-1]["timestamp_s"] - normalized[0]["timestamp_s"],
        "samples": normalized, "wp28_evaluation": wp28,
        "supplied_ideal_shaft_energy_j": supplied_energy,
        "required_ideal_shaft_energy_j": required_energy,
        "ideal_shaft_energy_margin_j": supplied_energy - required_energy,
        "energy_integral_method": "trapezoidal_time_integration_of_measured_T_times_omega",
        "all_sample_speed_and_torque_checks_passed": wp28["passed"],
        "energy_margin_nonnegative": supplied_energy >= required_energy,
        "calibration_certificates_independently_verified": False,
        "sensor_synchronization_independently_verified": False,
        "measurement_uncertainty_calculated": False,
        "transient_impulse_shape_or_friction_modelled": False,
        "balance_amplitude_or_rate_inferred": False,
        "reserve_duration_established": False,
        "hardware_test_authorized": False,
        "movement_design_release_authorized": False,
        "evidence_status": "CALCULATED_FROM_DECLARED_MEASURED_INPUTS",
    }
