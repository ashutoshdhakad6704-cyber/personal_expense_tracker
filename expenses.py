from validators import get_text, get_amount, get_date, get_expense_id
from storage import save_expenses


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
                save_expenses(expenses)

                print("Expense deleted successfully!")

            else:
                print("Deletion cancelled!")

            return

    print("Expense ID not found!")


def total_expenses(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f"Total Expenses: Rs. {total:.2f}")