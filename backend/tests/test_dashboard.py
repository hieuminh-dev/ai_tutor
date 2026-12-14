import unittest
from datetime import date

from app.routes.dashboard import _calculate_study_streaks


class StudyStreakTests(unittest.TestCase):
    def test_counts_current_and_longest_streak_including_today(self):
        today = date(2026, 12, 14)
        activity_dates = [
            date(2026, 12, 1),
            date(2026, 12, 2),
            date(2026, 12, 3),
            date(2026, 12, 12),
            date(2026, 12, 13),
            today,
            today,
        ]

        self.assertEqual(_calculate_study_streaks(activity_dates, today), (3, 3))

    def test_keeps_streak_active_when_last_study_was_yesterday(self):
        today = date(2026, 12, 14)
        activity_dates = [date(2026, 12, 11), date(2026, 12, 12), date(2026, 12, 13)]

        self.assertEqual(_calculate_study_streaks(activity_dates, today), (3, 3))

    def test_resets_current_streak_after_missed_day(self):
        today = date(2026, 12, 14)
        activity_dates = [date(2026, 12, 10), date(2026, 12, 11)]

        self.assertEqual(_calculate_study_streaks(activity_dates, today), (0, 2))

    def test_returns_zero_streaks_without_activity(self):
        self.assertEqual(_calculate_study_streaks([], date(2026, 12, 14)), (0, 0))


if __name__ == "__main__":
    unittest.main()
