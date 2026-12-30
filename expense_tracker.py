import csv
import os
from datetime import datetime
from collections import defaultdict

FILE_NAME = "expenses.csv"
FIELDNAMES = ["date", "category", "amount", "note"]

def ensure_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()

def load_expenses():
    ensure_file()
    expenses = []
    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                date = row["date"].strip()
                category = row["category"].strip()
                amount = float(row["amount"])
                note = row["note"].strip()
                datetime.strptime(date, "%Y-%m-%d")
                if not category or amount <= 0:
                    continue
                expenses.append({
                    "date": date,
                    "category": category,
                    "amount": amount,
                    "note": note
                })
            except Exception:
                continue
    return expenses

def save_expense(expense):
    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writerow(expense)

def add_expense(expenses):
    print("\n--- Add Expense ---")
    while True:
        date = input("Date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD format.")

    category = input("Category (Food, Travel, Shopping): ").strip()
    while not category:
        print("Category empty ga undakudadu.")
        category = input("Category: ").strip()

    while True:
        amount_input = input("Amount: ").strip()
        try:
            amount = float(amount_input)
            if amount <= 0:
                print("Amount 0 kanna ekkuva undali.")
                continue
            break
        except ValueError:
            print("Amount number eh undali.")

    note = input("Note: ").strip()
    expense = {
        "date": date,
        "category": category,
        "amount": amount,
        "note": note
    }
    expenses.append(expense)
    save_expense(expense)
    print("Expense added successfully!")

def show_expenses(expenses):
    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses yet.")
        return
    print(f"{'Date':<12} {'Category':<15} {'Amount':<10} Note")
    print("-" * 55)
    for e in expenses:
        print(f"{e['date']:<12} {e['category']:<15} {e['amount']:<10.2f} {e['note']}")

def totals_by_category(expenses):
    print("\n--- Total by Category ---")
    if not expenses:
        print("No expenses yet.")
        return
    totals = defaultdict(float)
    for e in expenses:
        totals[e["category"]] += e["amount"]
    for category, total in totals.items():
        print(f"{category}: Rs.{total:.2f}")
    print(f"Grand Total: Rs.{sum(totals.values()):.2f}")

def totals_by_month(expenses):
    print("\n--- Total by Month ---")
    if not expenses:
        print("No expenses yet.")
        return
    totals = defaultdict(float)
    for e in expenses:
        month = e["date"][:7]
        totals[month] += e["amount"]
    for month, total in sorted(totals.items()):
        print(f"{month}: Rs.{total:.2f}")

def import_messy_file(expenses):
    print("\n--- Import Messy CSV File ---")
    file_name = input("File name (default: messy_sample.csv): ").strip()
    if not file_name:
        file_name = "messy_sample.csv"

    if not os.path.exists(file_name):
        print(f"File not found: {file_name}")
        return

    skipped = 0
    imported = 0
    reasons = []

    with open(file_name, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for line_no, row in enumerate(reader, start=2):
            try:
                date = (row.get("date") or "").strip()
                category = (row.get("category") or "").strip()
                amount_str = (row.get("amount") or "").strip()
                note = (row.get("note") or "").strip()

                if not date or not category or not amount_str:
                    raise ValueError("Missing date, category or amount")

                datetime.strptime(date, "%Y-%m-%d")
                amount = float(amount_str)

                if amount <= 0:
                    raise ValueError("Amount must be greater than 0")

                expense = {
                    "date": date,
                    "category": category,
                    "amount": amount,
                    "note": note
                }
                expenses.append(expense)
                save_expense(expense)
                imported += 1
                print(f"Imported row {line_no}: {expense}")

            except Exception as error:
                skipped += 1
                reasons.append(f"Row {line_no}: {error} | Data: {row}")

    print(f"\nImport finished. Imported: {imported}, Skipped: {skipped}")
    if reasons:
        print("\nSkipped rows details:")
        for reason in reasons:
            print("-", reason)

def show_menu():
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Show Totals by Category")
    print("4. Show Totals by Month")
    print("5. Import Messy CSV File")
    print("6. Exit")

def main():
    expenses = load_expenses()
    print(f"Loaded {len(expenses)} expenses from {FILE_NAME}")

    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            totals_by_category(expenses)
        elif choice == "4":
            totals_by_month(expenses)
        elif choice == "5":
            import_messy_file(expenses)
        elif choice == "6":
            print("Bye! See you again.")
            break
        else:
            print("Invalid choice. Please enter 1 to 6.")

if __name__ == "__main__":
    main()