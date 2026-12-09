"""C-01 mechanical day/date calendar functional model.

A conventional 1-31 date and seven-day weekday model. This is not a
perpetual calendar and does not encode month lengths or an unsafe time window.
The real mechanism must supply a verified correction-permission interlock.
"""
from __future__ import annotations

from dataclasses import dataclass


WEEKDAYS = (
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday",
)


@dataclass(frozen=True)
class CalendarState:
    weekday_index: int
    date: int

    def __post_init__(self) -> None:
        if isinstance(self.weekday_index, bool) or not isinstance(self.weekday_index, int):
            raise ValueError("weekday_index must be an integer")
        if isinstance(self.date, bool) or not isinstance(self.date, int):
            raise ValueError("date must be an integer")
        if not 0 <= self.weekday_index < 7:
            raise ValueError("weekday_index must be from 0 through 6")
        if not 1 <= self.date <= 31:
            raise ValueError("date must be from 1 through 31")

    @property
    def weekday(self) -> str:
        return WEEKDAYS[self.weekday_index]


def daily_changeover(state: CalendarState) -> CalendarState:
    """Advance weekday and date together by one daily indexing event."""
    if not isinstance(state, CalendarState):
        raise ValueError("state must be a CalendarState")
    return CalendarState((state.weekday_index + 1) % 7, state.date % 31 + 1)


def correct_weekday(state: CalendarState, direction: int,
                    correction_permitted: bool) -> CalendarState:
    _require_correction_permission(correction_permitted)
    _require_direction(direction)
    if not isinstance(state, CalendarState):
        raise ValueError("state must be a CalendarState")
    return CalendarState((state.weekday_index + direction) % 7, state.date)


def correct_date(state: CalendarState, direction: int,
                 correction_permitted: bool) -> CalendarState:
    _require_correction_permission(correction_permitted)
    _require_direction(direction)
    if not isinstance(state, CalendarState):
        raise ValueError("state must be a CalendarState")
    return CalendarState(state.weekday_index, (state.date - 1 + direction) % 31 + 1)


def _require_correction_permission(permitted: bool) -> None:
    if permitted is not True:
        raise ValueError(
            "Calendar correction blocked: explicit test permission is required; "
            "this software guard does not verify physical safety"
        )


def _require_direction(direction: int) -> None:
    if isinstance(direction, bool) or not isinstance(direction, int) or direction not in (-1, 1):
        raise ValueError("Correction direction must be integer -1 or +1")


def month_end_correction_steps(month_length: int) -> int:
    """Manual date-advance steps to correct a 31-day display after month end."""
    if isinstance(month_length, bool) or not isinstance(month_length, int):
        raise ValueError("month_length must be an integer")
    if month_length not in (28, 29, 30, 31):
        raise ValueError("month_length must be 28, 29, 30 or 31")
    return 31 - month_length if month_length < 31 else 0


def calendar_event_energy_per_day(day_indexing_j: float,
                                  date_indexing_j: float,
                                  coincidence: bool = True) -> float:
    """Bookkeep supplied event-energy values under a declared coincidence convention.

    This helper does not measure event timing, peak load, transient torque,
    or physical calendar performance. For coincident events, supply the
    measured combined event energy as day_indexing_j and set date_indexing_j
    to zero. For independent events, supply each measured event energy.
    """
    from math import isfinite

    values = (day_indexing_j, date_indexing_j)
    if any(isinstance(value, bool) for value in values):
        raise ValueError("Event energies must be numeric, not boolean")
    try:
        day_energy, date_energy = (float(value) for value in values)
    except (TypeError, ValueError) as exc:
        raise ValueError("Event energies must be numeric") from exc
    if not isfinite(day_energy) or not isfinite(date_energy):
        raise ValueError("Event energies must be finite")
    if day_energy < 0 or date_energy < 0:
        raise ValueError("Event energies must be non-negative")
    if not isinstance(coincidence, bool):
        raise ValueError("coincidence must be boolean")
    if coincidence:
        if date_energy != 0:
            raise ValueError(
                "For coincident indexing, supply measured combined energy as day_indexing_j and zero date_indexing_j"
            )
        return day_energy
    return day_energy + date_energy
