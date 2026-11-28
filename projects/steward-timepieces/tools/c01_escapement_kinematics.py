"""Conditional event/kinematic model for the STEWARD C-01 Swiss-lever reference.

This model schedules declared events and computes ideal wheel-angle increments.
It does not solve tooth/pallet contact geometry, rigid-body dynamics, friction,
impulse energy, shock response, or manufacturing tolerances. Every convention
that changes the result is an explicit input; no C-01 tooth count is assumed.
"""
from __future__ import annotations

from math import isfinite
from typing import Any


class EscapementModelError(ValueError):
    """Invalid or incomplete escapement model input."""


def _number(value: Any, name: str) -> float:
    if isinstance(value, bool):
        raise EscapementModelError(f"{name} must be finite numeric")
    try:
        result = float(value)
    except (TypeError, ValueError) as exc:
        raise EscapementModelError(f"{name} must be finite numeric") from exc
    if not isfinite(result):
        raise EscapementModelError(f"{name} must be finite numeric")
    return result


def _positive_int(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise EscapementModelError(f"{name} must be a positive integer")
    return value


def build_event_schedule(data: dict[str, Any]) -> dict[str, Any]:
    """Build a finite event schedule from explicit, conditional conventions.

    Required fields: architecture, frequency_hz, events_per_cycle,
    escape_wheel_teeth, teeth_advanced_per_event, duration_s, source_revision,
    evidence_id and event_convention.
    """
    if not isinstance(data, dict):
        raise EscapementModelError("input must be an object")
    if data.get("architecture") != "swiss_lever_reference":
        raise EscapementModelError("architecture must be swiss_lever_reference")
    for field in ("source_revision", "evidence_id", "event_convention"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise EscapementModelError(f"{field} is required")
    frequency = _number(data.get("frequency_hz"), "frequency_hz")
    duration = _number(data.get("duration_s"), "duration_s")
    if frequency <= 0 or duration <= 0:
        raise EscapementModelError("frequency_hz and duration_s must be positive")
    events_per_cycle = _positive_int(data.get("events_per_cycle"), "events_per_cycle")
    teeth = _positive_int(data.get("escape_wheel_teeth"), "escape_wheel_teeth")
    advance = _positive_int(data.get("teeth_advanced_per_event"), "teeth_advanced_per_event")
    if advance > teeth:
        raise EscapementModelError("teeth_advanced_per_event cannot exceed wheel tooth count")
    event_rate = frequency * events_per_cycle
    interval = 1.0 / event_rate
    wheel_step = 360.0 * advance / teeth
    count = int(duration * event_rate + 1e-12)
    events = []
    for index in range(count):
        before = (index * wheel_step) % 360.0
        after = ((index + 1) * wheel_step) % 360.0
        events.append({
            "event_index": index + 1,
            "time_s": round((index + 1) * interval, 12),
            "event_role": "alternating_pallet_event",
            "pallet_side": "entry" if index % 2 == 0 else "exit",
            "wheel_angle_before_deg": round(before, 9),
            "wheel_angle_after_deg": round(after, 9),
            "wheel_advance_deg": round(wheel_step, 9),
        })
    wheel_revolutions_per_second = event_rate * advance / teeth
    return {
        "model_id": "C01-ESC-KIN-001",
        "architecture": data["architecture"],
        "source_revision": data["source_revision"],
        "evidence_id": data["evidence_id"],
        "event_convention": data["event_convention"],
        "inputs": {
            "frequency_hz": frequency,
            "events_per_cycle": events_per_cycle,
            "escape_wheel_teeth": teeth,
            "teeth_advanced_per_event": advance,
            "duration_s": duration,
        },
        "derived": {
            "full_balance_cycle_s": 1.0 / frequency,
            "event_rate_hz": event_rate,
            "event_interval_s": interval,
            "wheel_advance_per_event_deg": wheel_step,
            "wheel_revolutions_per_second": wheel_revolutions_per_second,
            "wheel_speed_rpm": wheel_revolutions_per_second * 60.0,
        },
        "events": events,
        "event_count": len(events),
        "model_status": "conditional_kinematic_screen_only",
        "physical_validation": False,
        "limitations": [
            "event convention is an explicit input and must be confirmed against the selected escapement geometry",
            "no tooth profile, pallet geometry, lock, draw, drop, impulse or safety geometry is solved",
            "no torque, energy, friction, impact, elastic deformation or shock dynamics are calculated",
            "no physical fit, manufacturability or timekeeping performance is established",
        ],
    }
