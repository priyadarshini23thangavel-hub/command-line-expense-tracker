import csv
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).with_name("expenses.csv")
FIELDNAMES = ["date", "category", "amount", "note"]


def create_data_file():
    """Create the CSV file with headers if it does not exist."""
    if not DATA_FILE.exists():
        with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def load_expenses():
    """Read saved expenses from the CSV file."""
    create_data_file()
    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def get_valid_date():
    while True:
        date_text = input("Date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
            return date_text
        except ValueError:
            print("Please enter a valid date in YYYY-MM-DD format.")


def get_valid_amount():
    while True:
        amount_text = input("Amount: ").strip()
        if not amount_text:
            print("Amount cannot be empty. Please try again.")
            continue
        try:
            amount = float(amount_text)
            if amount <= 0:
                print("Amount must be greater than zero.")
                continue
            return amount
        except ValueError:
            print("Please enter a valid number, such as 120 or 45.50.")


def add_expense():
    print("\n--- Add an Expense ---")
    date = get_valid_date()

    category = input("Category (e.g. Food, Travel, Books): ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Category: ").strip()

    amount = get_valid_amount()
    note = input("Note (optional): ").strip()

    create_data_file()
    with DATA_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writerow({
            "date": date,
            "category": category.title(),
            "amount": f"{amount:.2f}",
            "note": note
        })

    print("Expense saved successfully!")


def show_monthly_summary():
    print("\n--- Monthly Summary ---")
    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month. Please use YYYY-MM, for example 2026-12.")
        return

    expenses = load_expenses()
    monthly_expenses = [
        expense for expense in expenses
        if expense["date"].startswith(month)
    ]

    if not monthly_expenses:
        print(f"No expenses found for {month}.")
        return

    total = 0.0
    category_totals = {}

    for expense in monthly_expenses:
        amount = float(expense["amount"])
        total += amount
        category = expense["category"]
        category_totals[category] = category_totals.get(category, 0.0) + amount

    largest = max(monthly_expenses, key=lambda item: float(item["amount"]))

    print(f"\nSummary for {month}")
    print("-" * 32)
    print(f"Total spent: Rs. {total:.2f}")
    print("\nSpending by category:")
    for category, amount in sorted(category_totals.items()):
        print(f"  {category}: Rs. {amount:.2f}")

    print("\nLargest expense:")
    print(f"  Rs. {float(largest['amount']):.2f} - {largest['category']}")
    print(f"  Date: {largest['date']}")
    if largest["note"]:
        print(f"  Note: {largest['note']}")


def main():
    create_data_file()
    while True:
        print("\n====== Command-Line Expense Tracker ======")
        print("1. Add an expense")
        print("2. View monthly summary")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_monthly_summary()
        elif choice == "3":
            print("Thank you for using the Expense Tracker!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
