# Expense Tracker
# A small terminal program to keep track of your daily spending.
# Your data is saved in a file called expenses.json next to this script.

import json
import os
import sys
from datetime import date

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.json")


def load_expenses():
    """Read the saved expenses (or return an empty list if there is no file yet)."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except ValueError:
        # stop here so we never overwrite a file we could not read
        print("Could not read expenses.json. Fix or delete the file and try again.")
        sys.exit(1)


def save_expenses(expenses):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=2)


def ask_amount():
    while True:
        text = input("Amount: ").strip().replace(",", ".")
        try:
            amount = float(text)
        except ValueError:
            print("Please type a number, for example 12.50")
            continue
        if amount <= 0:
            print("The amount must be bigger than 0.")
            continue
        return round(amount, 2)


def ask_date():
    while True:
        text = input("Date as YYYY-MM-DD (press Enter for today): ").strip()
        if text == "":
            return date.today().isoformat()
        try:
            return date.fromisoformat(text).isoformat()
        except ValueError:
            print("That is not a valid date. Example: 2026-12-31")


def add_expense(expenses):
    amount = ask_amount()
    category = input("Category (food, transport, books...): ").strip().lower() or "other"
    note = input("Note (optional): ").strip()
    day = ask_date()

    expenses.append({"date": day, "amount": amount, "category": category, "note": note})
    save_expenses(expenses)
    print("Saved.")


def show_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    expenses.sort(key=lambda e: e["date"])   # oldest first
    print()
    for number, e in enumerate(expenses, start=1):
        print(f"{number:>3}. {e['date']}  {e['amount']:>9.2f}  {e['category']:<12} {e['note']}")


def show_summary(expenses):
    if not expenses:
        print("No expenses yet.")
        return

    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    grand_total = sum(totals.values())

    print("\nSpending by category:")
    # biggest category first
    for category, total in sorted(totals.items(), key=lambda item: item[1], reverse=True):
        percent = total / grand_total * 100
        bar = "#" * int(percent / 5)   # one # for every 5 percent
        print(f"  {category:<12} {total:>9.2f}  {percent:>5.1f}%  {bar}")
    print(f"  {'TOTAL':<12} {grand_total:>9.2f}")


def show_this_month(expenses):
    prefix = date.today().strftime("%Y-%m")   # for example "2026-12"
    total = sum(e["amount"] for e in expenses if e["date"].startswith(prefix))
    print(f"\nTotal spent in {prefix}: {total:.2f}")


def delete_expense(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    show_expenses(expenses)
    text = input("\nNumber of the expense to delete (or press Enter to cancel): ").strip()
    if text == "":
        return
    if not text.isdigit() or not 1 <= int(text) <= len(expenses):
        print("That number is not in the list.")
        return
    removed = expenses.pop(int(text) - 1)
    save_expenses(expenses)
    print("Deleted:", removed["date"], removed["amount"], removed["category"])


def main():
    expenses = load_expenses()

    while True:
        print("\n=== EXPENSE TRACKER ===")
        print("1. Add an expense")
        print("2. Show all expenses")
        print("3. Summary by category")
        print("4. Total for this month")
        print("5. Delete an expense")
        print("6. Quit")
        choice = input("Choose (1-6): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            show_this_month(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            print("Bye!")
            break
        else:
            print("Please choose a number from 1 to 6.")


if __name__ == "__main__":
    main()
