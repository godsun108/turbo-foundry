import unittest

from c01_month_indication import (
    MonthIndicationState, advance_day, correct_month,
    month_wheel_position, month_index_energy_per_year,
)


class MonthIndicationTests(unittest.TestCase):
    def test_normal_day_does_not_advance_month(self):
        state = MonthIndicationState(0, 14, 2)
        self.assertEqual(advance_day(state, 31),
                         MonthIndicationState(0, 15, 3))

    def test_explicit_month_end_advances_month_and_weekday(self):
        state = MonthIndicationState(0, 31, 6)
        self.assertEqual(advance_day(state, 31),
                         MonthIndicationState(1, 1, 0))

    def test_february_lengths_are_explicit_program_inputs(self):
        self.assertEqual(advance_day(MonthIndicationState(1, 28, 1), 28),
                         MonthIndicationState(2, 1, 2))
        self.assertEqual(advance_day(MonthIndicationState(1, 29, 1), 29),
                         MonthIndicationState(2, 1, 2))

    def test_april_rollover(self):
        self.assertEqual(advance_day(MonthIndicationState(3, 30, 4), 30),
                         MonthIndicationState(4, 1, 5))

    def test_december_wraps_to_january(self):
        self.assertEqual(advance_day(MonthIndicationState(11, 31, 0), 31),
                         MonthIndicationState(0, 1, 1))

    def test_month_quickset_is_independent(self):
        state = MonthIndicationState(0, 17, 3)
        self.assertEqual(correct_month(state, 1, True),
                         MonthIndicationState(1, 17, 3))
        self.assertEqual(correct_month(state, -1, True),
                         MonthIndicationState(11, 17, 3))

    def test_month_quickset_requires_permission(self):
        with self.assertRaises(ValueError):
            correct_month(MonthIndicationState(0, 1, 0), 1, False)

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            MonthIndicationState(12, 1, 0)
        with self.assertRaises(ValueError):
            advance_day(MonthIndicationState(1, 31, 0), 30)
        with self.assertRaises(ValueError):
            advance_day(MonthIndicationState(0, 1, 0), 27)
        with self.assertRaises(ValueError):
            correct_month(MonthIndicationState(0, 1, 0), 0, True)

    def test_month_wheel_and_energy_bookkeeping(self):
        self.assertEqual(month_wheel_position(11), 11)
        self.assertAlmostEqual(month_index_energy_per_year(0.002), 0.024)
        with self.assertRaises(ValueError):
            month_index_energy_per_year(-0.1)


if __name__ == "__main__":
    unittest.main()
