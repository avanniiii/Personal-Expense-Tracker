import os
import tempfile
import unittest

from main import (
    add_expense, get_expenses, total_expenses,
    category_summary, monthly_summary
)


class TestExpenseTracker(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.csv_path = os.path.join(self.temp_dir.name, "test_expenses.csv")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_and_view_expense(self):
        add_expense("2026-11-25", "Food", 250, "Lunch", self.csv_path)
        rows = get_expenses(self.csv_path)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["category"], "Food")
        self.assertEqual(float(rows[0]["amount"]), 250)

    def test_total_expenses(self):
        add_expense("2026-11-25", "Food", 250, "Lunch", self.csv_path)
        add_expense("2026-11-25", "Travel", 100, "Bus", self.csv_path)
        self.assertEqual(total_expenses(self.csv_path), 350)

    def test_category_summary(self):
        add_expense("2026-11-25", "Food", 250, "Lunch", self.csv_path)
        add_expense("2026-11-26", "Food", 100, "Snacks", self.csv_path)
        summary = category_summary(self.csv_path)
        self.assertEqual(summary["Food"], 350)

    def test_monthly_summary(self):
        add_expense("2026-11-25", "Food", 250, "Lunch", self.csv_path)
        add_expense("2026-10-10", "Travel", 100, "Bus", self.csv_path)
        self.assertEqual(monthly_summary("2026-11", self.csv_path), 250)

    def test_reject_invalid_amount(self):
        with self.assertRaises(ValueError):
            add_expense("2026-11-25", "Food", -10, "Lunch", self.csv_path)

    def test_reject_invalid_date(self):
        with self.assertRaises(ValueError):
            add_expense("25-11-2026", "Food", 10, "Lunch", self.csv_path)


if __name__ == "__main__":
    unittest.main()
