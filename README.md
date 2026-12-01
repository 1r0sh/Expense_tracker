# Expense Tracker (Python)

A simple terminal program to track your daily spending.
You can add expenses (amount, category, note, date), list them, see a summary
by category, check the total of the current month, and delete mistakes.
The data is saved in `expenses.json`, so it is still there next time you run it.

## How to run
You need Python 3 installed. Then, in the project folder:

    python expense_tracker.py

(on some systems the command is `python3 expense_tracker.py`)

No extra libraries are needed.

## Notes
- Amounts have no currency symbol, so you can use any currency.
- `expenses.json` is created on the first save. It is listed in `.gitignore`
  so your personal spending data does not get uploaded to GitHub.

## What I practiced
- Functions, loops, lists and dictionaries
- Reading and writing JSON files
- Checking user input and working with dates
