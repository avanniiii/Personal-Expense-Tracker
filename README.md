# Personal Expense Tracker

A small Python command-line application for recording and reviewing personal expenses. It stores entries in a CSV file, so the data remains available between runs.

## Features
- Add an expense with date, category, amount and description
- View all saved expenses
- Calculate the overall expense total
- View category-wise totals
- Calculate the total for a selected month
- View total expenses grouped by category.

## Requirements
- Python 3.8 or later
- No third-party packages are required

## Run the application
```bash
python3 main.py
```

The program creates `expenses.csv` automatically when it is first run.

## Run unit tests
```bash
python3 -m unittest -v
```

## Example test data
| Date | Category | Amount (Rs.) | Description |
|---|---|---:|---|
| 2026-11-25 | Food | 250 | Lunch |
| 2026-11-25 | Travel | 100 | Bus fare |
| 2026-11-26 | Shopping | 500 | Clothes |

With these three entries, the overall total should be Rs. 850.

## Project files
- `main.py` – application logic and command-line menu
- `test_main.py` – automated unit tests
- `expenses.csv` – generated local data file (not committed to Git)
