import unittest
import pandas as pd
from expense_analysis import clean_expenses, analyze_expenses

class ExpenseCleaningTests(unittest.TestCase):
    def test_duplicate_is_removed(self):
        df = pd.DataFrame([
            ["2026-01-01", "Food", 100, "Lunch"],
            ["2026-01-01", "Food", 100, "Lunch"],
        ], columns=["date", "category", "amount", "description"])
        self.assertEqual(len(clean_expenses(df)), 1)

    def test_missing_category_and_amount_are_handled(self):
        df = pd.DataFrame([
            ["2026-01-01", None, 100, "A"],
            ["2026-01-02", "Food", None, "B"],
        ], columns=["date", "category", "amount", "description"])
        result = clean_expenses(df)
        self.assertIn("Uncategorized", result["category"].tolist())
        self.assertFalse(result["amount"].isna().any())

    def test_negative_amount_is_removed(self):
        df = pd.DataFrame([
            ["2026-01-01", "Food", -5, "Invalid"],
            ["2026-01-02", "Food", 20, "Valid"],
        ], columns=["date", "category", "amount", "description"])
        result = clean_expenses(df)
        self.assertEqual(len(result), 1)
        self.assertEqual(result.iloc[0]["amount"], 20)

    def test_empty_input_is_supported(self):
        df = pd.DataFrame(columns=["date", "category", "amount", "description"])
        result = clean_expenses(df)
        self.assertEqual(len(result), 0)
        self.assertEqual(len(analyze_expenses(result)), 0)

    def test_category_totals(self):
        df = pd.DataFrame([
            ["2026-01-01", "Food", 100, "A"],
            ["2026-01-02", "Food", 50, "B"],
            ["2026-01-03", "Travel", 30, "C"],
        ], columns=["date", "category", "amount", "description"])
        result = analyze_expenses(clean_expenses(df))
        food_total = result.loc[result["category"] == "Food", "amount"].iloc[0]
        self.assertEqual(food_total, 150)

if __name__ == "__main__":
    unittest.main()
