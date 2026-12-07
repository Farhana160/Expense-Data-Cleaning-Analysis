# Expense Data Cleaning & Exploratory Analysis

## Project Overview
This project focuses on cleaning and analysing a fictional expense dataset using Python, NumPy, Pandas and Matplotlib.

The main objective is to handle missing values, remove duplicate records, calculate category-wise expenses and visualize the results.

## Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib

## Project Files

| File Name | Description |
|---|---|
| `expenses.csv` | Original expense dataset |
| `clean.csv` | Cleaned expense dataset |
| `expense_analysis.py` | Python source code for cleaning and analysis |
| `category_totals.csv` | Category-wise expense totals |
| `category_expenses.png` | Bar chart of category-wise expenses |
| `test_expense_analysis.py` | Unit testing file |
| `test_results.txt` | Testing execution evidence |

## How to Run the Project

1. Install Python 3.9 or above.
2. Install the required libraries:

```bash
pip install pandas numpy matplotlib
```

3. Run the Python program:

```bash
python expense_analysis.py
```

4. Run the test cases:

```bash
python -m unittest test_expense_analysis -v
```

## Data Cleaning Steps
- Identified and removed duplicate records.
- Handled missing category values.
- Replaced missing expense amounts using the median.
- Removed invalid negative expense values.
- Standardized date and category formats.
- Generated the cleaned CSV file.

## Observations
- The original dataset contains 16 records.
- Duplicate and invalid records were handled during cleaning.
- Shopping recorded the highest total expense.
- Transport recorded the lowest total expense.
- Category-wise expenses were visualized using a bar chart.

## Testing
Five test cases were performed, covering:
- Duplicate record removal.
- Missing-value handling.
- Negative expense values.
- Empty dataset.
- Category-wise expense calculation.

All five test cases passed successfully.

## Limitations
- The dataset is fictional and contains a limited number of records.
- Missing expense amounts are filled using the median.
- The analysis does not include budget forecasting or currency conversion.

## Conclusion
This project demonstrates basic data cleaning, exploratory data analysis and visualization using Python libraries.
