"""WP-79 regression tests for the C-01 weekday/date-only state contract."""

import unittest

from c01_calendar_model import (
    CalendarState,
    calendar_event_energy_per_day,
    correct_date,
    correct_weekday,
    daily_changeover,
    month_end_correction_steps,
)


class WP79WeekdayDateContractTests(unittest.TestCase):
    def test_seven_daily_events_return_to_initial_weekday(self):
        state = CalendarState(3, 12)
        for _ in range(7):
            state = daily_changeover(state)
        self.assertEqual(state.weekday_index, 3)

    def test_thirty_one_daily_events_return_to_initial_date(self):
        state = CalendarState(2, 17)
        for _ in range(31):
            state = daily_changeover(state)
        self.assertEqual(state.date, 17)

    def test_each_daily_event_advances_both_indications_once(self):
        before = CalendarState(6, 31)
        after = daily_changeover(before)
        self.assertEqual(after, CalendarState(0, 1))

    def test_date_correction_never_changes_weekday(self):
        for direction in (-1, 1):
            before = CalendarState(4, 31)
            after = correct_date(before, direction, True)
            self.assertEqual(after.weekday_index, before.weekday_index)
            self.assertEqual(after.date, 1 if direction == 1 else 30)

    def test_weekday_correction_never_changes_date(self):
        for direction in (-1, 1):
            before = CalendarState(6, 18)
            after = correct_weekday(before, direction, True)
            self.assertEqual(after.date, before.date)
            self.assertEqual(after.weekday_index, 0 if direction == 1 else 5)

    def test_shorter_month_procedure_is_manual_date_only(self):
        expected = {28: 3, 29: 2, 30: 1, 31: 0}
        for month_length, steps in expected.items():
            self.assertEqual(month_end_correction_steps(month_length), steps)
            # The daily changeover first advances the date to the first
            # out-of-month position (29/30/31/1). Manual correction then
            # advances only the date wheel to 1; it never changes weekday.
            state = daily_changeover(CalendarState(5, month_length))
            weekday_after_daily_changeover = state.weekday_index
            for _ in range(steps):
                state = correct_date(state, 1, True)
            self.assertEqual(state.date, 1)
            self.assertEqual(state.weekday_index, weekday_after_daily_changeover)

    def test_correction_requires_explicit_test_permission(self):
        state = CalendarState(1, 9)
        with self.assertRaises(ValueError):
            correct_date(state, 1, False)
        with self.assertRaises(ValueError):
            correct_weekday(state, 1, False)

    def test_mechanical_state_has_no_month_or_month_length_field(self):
        state = CalendarState(0, 1)
        self.assertEqual(set(state.__dataclass_fields__), {"weekday_index", "date"})
        self.assertFalse(hasattr(state, "month_index"))
        self.assertFalse(hasattr(state, "month_length"))

    def test_invalid_correction_direction_is_rejected(self):
        state = CalendarState(0, 1)
        for direction in (0, True, False, 1.0, -1.0):
            with self.subTest(direction=direction):
                with self.assertRaises(ValueError):
                    correct_date(state, direction, True)
                with self.assertRaises(ValueError):
                    correct_weekday(state, direction, True)

    def test_full_217_event_joint_supercycle_returns_to_initial_state(self):
        initial = CalendarState(4, 23)
        state = initial
        for _ in range(217):  # lcm(7, 31)
            state = daily_changeover(state)
        self.assertEqual(state, initial)

    def test_joint_supercycle_repeats_without_state_drift(self):
        initial = CalendarState(6, 31)
        state = initial
        for _ in range(217 * 3):
            state = daily_changeover(state)
        self.assertEqual(state, initial)

    def test_correction_independence_exhaustively_across_all_states(self):
        for weekday in range(7):
            for date in range(1, 32):
                state = CalendarState(weekday, date)
                for direction in (-1, 1):
                    corrected_date = correct_date(state, direction, True)
                    self.assertEqual(corrected_date.weekday_index, weekday)
                    self.assertEqual(corrected_date.date, (date - 1 + direction) % 31 + 1)

                    corrected_weekday = correct_weekday(state, direction, True)
                    self.assertEqual(corrected_weekday.date, date)
                    self.assertEqual(corrected_weekday.weekday_index, (weekday + direction) % 7)

    def test_state_fields_require_integers_not_booleans_or_floats(self):
        for weekday, date in ((True, 1), (1.0, 1), (1, True), (1, 2.0)):
            with self.subTest(weekday=weekday, date=date):
                with self.assertRaises(ValueError):
                    CalendarState(weekday, date)

    def test_month_length_requires_integer(self):
        for month_length in (True, 28.0, "28"):
            with self.subTest(month_length=month_length):
                with self.assertRaises(ValueError):
                    month_end_correction_steps(month_length)

    def test_calendar_energy_helper_rejects_nonfinite_and_boolean_inputs(self):
        for values in ((float("nan"), 0.0), (0.0, float("inf")), (True, 0.0)):
            with self.subTest(values=values):
                with self.assertRaises(ValueError):
                    calendar_event_energy_per_day(*values)

    def test_calendar_energy_helper_requires_boolean_coincidence_flag(self):
        with self.assertRaises(ValueError):
            calendar_event_energy_per_day(0.002, 0.0, coincidence=1)


if __name__ == "__main__":
    unittest.main()
