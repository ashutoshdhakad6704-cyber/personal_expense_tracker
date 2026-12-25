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

def add_expense(expenses):
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    date = input("Enter date (YYYY-MM-DD): ")

    expense = {
        "id": max((e["id"] for e in expenses), default=0) + 1,
        "name": name,
        "amount": amount,
        "category": category,
        "date": date
    }

    expenses.append(expense)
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

def total_expenses(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]
    print(f"Total Expenses: Rs. {total:.2f}")

def update_expenses(expenses):
    if not expenses:
        print("No expenses found!")
        return 
    
    view_expenses(expenses)
    expense_id = int(input("Enter expense ID to update: "))

    for expense in expenses:
        if expense["id"] == expense_id:
            name = input("Enter new expense name: ")
            amount = float(input("Enter new amount: "))
            category = input("Enter new category: ")
            date = input("Enter new date (YYYY-MM-DD): ")

            expense["name"] = name
            expense["amount"] = amount
            expense["category"] = category
            expense["date"] = date

            print("Expense updated successfully!")
            return

    print("Expense ID not found!")

def delete_expense(expenses):
    if not expenses:
        print("No expenses found!")
        return

    view_expenses(expenses)

    expense_id = int(input("Enter expense ID to delete: "))

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            print("Expense deleted successfully!")
            return

    print("Expense ID not found!")

def main():
    print("Welcome to Personal Expense Tracker!")
    expenses = []
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            print("Updating expenses...")

        elif choice == "4":
            print("Deleting expenses...")

        elif choice == "5":
            total_expenses(expenses)

        elif choice == "6":
            print("Exiting application")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()