import json
from pathlib import Path

FILE_NAME = Path(__file__).parent / "expenses.json"


from datetime import datetime
import math


def show_menu():
    print("\n================================")
    print("    PERSONAL EXPENSE TRACKER")
    print("================================")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Update Expense")
    print("4. Delete Expense")
    print("5. Total Expenses")
    print("6. Exit")
    print("================================")


def get_text(message):

    value = input(message).strip()

    if len(value) == 0:
        print("Input cannot be empty!")

    return value


def get_amount(message):
    while True:
        try:
            amount = float(input(message))

            if not math.isfinite(amount) or amount <= 0:
                print("Enter a valid positive amount!")
            else:
                return amount

        except ValueError:
            print("Invalid amount! Enter a number.")


def get_date(message):
    while True:
        date = input(message).strip()

        try:
            parsed_date = datetime.strptime(date, "%Y-%m-%d")

            if parsed_date.strftime("%Y-%m-%d") != date:
                print("Please use YYYY-MM-DD format.")
                continue

            return date

        except ValueError:
            print("Invalid date! Use YYYY-MM-DD format.")


def get_expense_id(message):
    while True:
        try:
            expense_id = int(input(message))

            if expense_id <= 0:
                print("ID must be greater than zero!")
            else:
                return expense_id

        except ValueError:
            print("Invalid ID! Enter a whole number.")


def add_expense(expenses):
    name = get_text("Enter expense name: ")
    amount = get_amount("Enter amount: ")
    category = get_text("Enter category: ")
    date = get_date("Enter date (YYYY-MM-DD): ")

    expense = {
        "id": max((e["id"] for e in expenses), default=0) + 1,
        "name": name,
        "amount": amount,
        "category": category,
        "date": date
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added successfully!")


def view_expenses(expenses):
    if not expenses:
        print("No expenses found!")
        return

    print("\n========== ALL EXPENSES ==========")

    for expense in expenses:
        print(f"ID: {expense['id']}")
        print(f"Name: {expense['name']}")
        print(f"Amount: Rs. {expense['amount']:.2f}")
        print(f"Category: {expense['category']}")
        print(f"Date: {expense['date']}")
        print("----------------------------------")


def update_expense(expenses):
    if not expenses:
        print("No expenses found!")
        return

    view_expenses(expenses)

    expense_id = get_expense_id("Enter expense ID to update: ")

    for expense in expenses:
        if expense["id"] == expense_id:
            expense["name"] = get_text("Enter new name: ")
            expense["amount"] = get_amount("Enter new amount: ")
            expense["category"] = get_text("Enter new category: ")
            expense["date"] = get_date("Enter new date: ")

            save_expenses(expenses)
            print("Expense updated successfully!")
            return

    print("Expense ID not found!")


def delete_expense(expenses):
    if not expenses:
        print("No expenses found!")
        return

    view_expenses(expenses)

    expense_id = get_expense_id("Enter expense ID to delete: ")

    for expense in expenses:
        if expense["id"] == expense_id:

            confirm = input("Confirm deletion (y/n): ").strip().lower()

            if confirm == "y":
                expenses.remove(expense)
                print("Expense deleted successfully!")
            else:
                print("Deletion cancelled!")

            return

    save_expenses(expenses)
    print("Expense ID not found!")


def total_expenses(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f"Total Expenses: Rs. {total:.2f}")

def save_expenses(expenses):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)

def load_expenses():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

def main():
    expenses = load_expenses()
    
    print("Welcome to Personal Expense Tracker!")

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            update_expense(expenses)

        elif choice == "4":
            delete_expense(expenses)

        elif choice == "5":
            total_expenses(expenses)

        elif choice == "6":
            print("Exiting application...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
