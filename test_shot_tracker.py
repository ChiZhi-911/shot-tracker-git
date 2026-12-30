"""Commit 6 加入的單元測試；Commit 7 故意製造命中率公式錯誤時應有測試失敗。"""
import unittest
from shot_tracker import (
    PRACTICE_LOGS,
    best_drill,
    format_report,
    overall_fg_pct,
    total_stats,
)


class ShotTrackerTests(unittest.TestCase):
    def test_total_stats(self):
        self.assertEqual(total_stats(PRACTICE_LOGS), (60, 36))

    def test_overall_fg_pct(self):
        self.assertAlmostEqual(overall_fg_pct(PRACTICE_LOGS), 60.0)

    def test_best_drill(self):
        self.assertEqual(best_drill(PRACTICE_LOGS)["drill"], "罰球訓練")

    def test_empty_logs(self):
        self.assertEqual(total_stats([]), (0, 0))
        self.assertEqual(overall_fg_pct([]), 0.0)
        self.assertIsNone(best_drill([]))

    def test_zero_attempts_skipped(self):
        logs = [
            {"drill": "熱身空紀錄", "attempts": 0, "made": 0},
            {"drill": "罰球", "attempts": 10, "made": 7},
        ]
        self.assertEqual(best_drill(logs)["drill"], "罰球")

    def test_invalid_made_gt_attempts(self):
        with self.assertRaises(ValueError):
            format_report([{"drill": "異常測試", "attempts": 5, "made": 6}])

    def test_report_contains_summary(self):
        report = format_report(PRACTICE_LOGS)
        self.assertIn("總出手數：60 球｜總命中數：36 球", report)
        self.assertIn("整體命中率：60.0%", report)
        self.assertIn("命中率最佳項目：罰球訓練（80.0%）", report)


if __name__ == "__main__":
    unittest.main()
