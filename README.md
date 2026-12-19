# Command-Line Expense Tracker

A beginner-friendly Python terminal application to record daily expenses, save them in a CSV file, and view a monthly spending summary.

## Features

- Add an expense with date, category, amount, and an optional note.
- Validates dates and rejects empty, invalid, zero, or negative amounts.
- Saves every expense in `expenses.csv`, so records remain after restarting the program.
- Shows monthly total spending, spending by category, and the largest expense.
- Uses Python functions, lists, dictionaries, loops, input validation, and CSV file handling.

## Requirements

- Python 3.8 or newer
- No external packages required

## How to run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python main.py
```

On some systems, use `python3 main.py`.

## Example menu

```text
====== Command-Line Expense Tracker ======
1. Add an expense
2. View monthly summary
3. Exit
Choose an option (1-3): 1
```

## Example: add an expense

```text
--- Add an Expense ---
Date (YYYY-MM-DD): 2026-12-02
Category (e.g. Food, Travel, Books): Food
Amount: 150
Note (optional): Lunch
Expense saved successfully!
```

## Example: monthly summary

With the sample records in `expenses.csv`, choose option 2 and enter `2026-12`:

```text
Summary for 2026-12
--------------------------------
Total spent: Rs. 570.00

Spending by category:
  Books: Rs. 250.00
  Food: Rs. 200.00
  Travel: Rs. 120.00

Largest expense:
  Rs. 250.00 - Books
  Date: 2026-12-05
  Note: Python book
```

The exact summary changes as you add or edit expenses.

## Project files

```text
command-line-expense-tracker/
├── main.py
├── expenses.csv
└── README.md
```

## Data format

The CSV file uses four columns:

- `date`: expense date in `YYYY-MM-DD` format
- `category`: expense category
- `amount`: positive amount
- `note`: optional description

The program creates `expenses.csv` automatically if it is missing.

## Validation checks

- Date must be a real date in `YYYY-MM-DD` format.
- Category cannot be empty.
- Amount cannot be empty, non-numeric, zero, or negative.
- Month for the summary must use `YYYY-MM` format.

## Author

Created as a Python beginner project to practise functions, lists, dictionaries, input validation, and file handling.
