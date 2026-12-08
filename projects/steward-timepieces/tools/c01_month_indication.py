"""Legacy twelve-position month-indication research model; not part of C-01.

Retained for historical research only. C-01 has no month indication; do not use this module as a C-01 interface, requirement, or CAD input.

This is a calendar-state model, not a physical cam, gear, or torque model.
The month boundary is an explicit input supplied by the selected mechanism;
the model does not infer month length, leap years, or an annual program.
"""
from __future__ import annotations

from dataclasses import dataclass

MONTHS = (
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
)


@dataclass(frozen=True)
class MonthIndicationState:
    month_index: int
    date: int
    weekday_index: int

    def __post_init__(self) -> None:
        if isinstance(self.month_index, bool) or not isinstance(self.month_index, int) or not 0 <= self.month_index < 12:
            raise ValueError("month_index must be an integer from 0 through 11")
        if isinstance(self.date, bool) or not isinstance(self.date, int) or not 1 <= self.date <= 31:
            raise ValueError("date must be an integer from 1 through 31")
        if isinstance(self.weekday_index, bool) or not isinstance(self.weekday_index, int) or not 0 <= self.weekday_index < 7:
            raise ValueError("weekday_index must be an integer from 0 through 6")

    @property
    def month_name(self) -> str:
        return MONTHS[self.month_index]


def advance_day(state: MonthIndicationState, month_length: int) -> MonthIndicationState:
    """Advance one day; month_length is an explicit verified program input."""
    if isinstance(month_length, bool) or not isinstance(month_length, int) or month_length not in (28, 29, 30, 31):
        raise ValueError("month_length must be 28, 29, 30, or 31")
    if state.date > month_length:
        raise ValueError("date cannot exceed supplied month_length")
    if state.date == month_length:
        return MonthIndicationState((state.month_index + 1) % 12, 1,
                                    (state.weekday_index + 1) % 7)
    return MonthIndicationState(state.month_index, state.date + 1,
                                (state.weekday_index + 1) % 7)


def correct_month(state: MonthIndicationState, direction: int,
                  correction_permitted: bool) -> MonthIndicationState:
    """Independently quick-set the 12-position month indication."""
    if not correction_permitted:
        raise ValueError("month correction is not permitted in the supplied mechanical state")
    if isinstance(direction, bool) or direction not in (-1, 1):
        raise ValueError("direction must be -1 or +1")
    return MonthIndicationState((state.month_index + direction) % 12,
                                state.date, state.weekday_index)


def month_wheel_position(month_index: int) -> int:
    """Return the zero-based position of a 12-position month indicator."""
    if isinstance(month_index, bool) or not isinstance(month_index, int) or not 0 <= month_index < 12:
        raise ValueError("month_index must be an integer from 0 through 11")
    return month_index


def month_index_energy_per_year(energy_per_index_j: float) -> float:
    """Annual idealized index energy for twelve supplied monthly index events."""
    value = float(energy_per_index_j)
    if value < 0 or value != value or value in (float("inf"), float("-inf")):
        raise ValueError("energy_per_index_j must be finite and non-negative")
    return 12.0 * value
