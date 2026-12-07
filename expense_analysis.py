"""
Expense Data Cleaning & Exploratory Analysis
Run from the project directory: python expense_analysis.py
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
INPUT_FILE = ROOT / "expenses.csv"
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

def clean_expenses(df: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy: standardize text, remove duplicates,
    discard invalid amounts, and fill missing values transparently.
    """
    cleaned = df.copy()
    cleaned["date"] = pd.to_datetime(cleaned["date"], errors="coerce")
    cleaned["category"] = cleaned["category"].astype("string").str.strip().str.title()
    cleaned["description"] = cleaned["description"].astype("string").str.strip()
    cleaned["amount"] = pd.to_numeric(cleaned["amount"], errors="coerce")

    # Remove exact duplicate rows before imputing missing fields.
    cleaned = cleaned.drop_duplicates()

    # Rows without a valid date or positive expense amount are not usable.
    cleaned = cleaned.dropna(subset=["date"])
    cleaned = cleaned[cleaned["amount"].isna() | (cleaned["amount"] >= 0)]

    # Fill missing category with an explicit label and missing amount
    # with the median of valid amounts (rather than silently dropping rows).
    cleaned["category"] = cleaned["category"].fillna("Uncategorized")
    median_amount = cleaned["amount"].median()
    if pd.isna(median_amount):
        median_amount = 0.0
    cleaned["amount"] = cleaned["amount"].fillna(median_amount)

    cleaned["description"] = cleaned["description"].fillna("No description")
    cleaned["amount"] = cleaned["amount"].astype(float).round(2)
    return cleaned.sort_values("date").reset_index(drop=True)

def analyze_expenses(cleaned: pd.DataFrame):
    totals = (cleaned.groupby("category", as_index=False)["amount"]
              .sum().sort_values("amount", ascending=False))
    totals["amount"] = totals["amount"].round(2)
    return totals

def create_chart(totals: pd.DataFrame, output_path: Path):
    plt.figure(figsize=(9, 5))
    plt.bar(totals["category"], totals["amount"])
    plt.title("Total Expenses by Category")
    plt.xlabel("Expense Category")
    plt.ylabel("Total Amount")
    plt.xticks(rotation=25, ha="right")
    plt.grid(axis="y", linestyle="--", alpha=0.35)
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()

def main():
    original = pd.read_csv(INPUT_FILE)
    cleaned = clean_expenses(original)
    totals = analyze_expenses(cleaned)

    cleaned.to_csv(OUTPUT_DIR / "clean.csv", index=False, date_format="%Y-%m-%d")
    totals.to_csv(OUTPUT_DIR / "category_totals.csv", index=False)
    create_chart(totals, OUTPUT_DIR / "category_expenses.png")

    print(f"Original records: {len(original)}")
    print(f"Cleaned records: {len(cleaned)}")
    print(f"Duplicates removed: {len(original) - len(original.drop_duplicates())}")
    print("\nCategory-wise totals:")
    print(totals.to_string(index=False))
    print(f"\nOverall expense total: {cleaned['amount'].sum():.2f}")
    print(f"Files saved in: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
