from expenses import (
    add_expense,
    view_expenses,
    update_expense,
    delete_expense,
    total_expenses
)

from storage import load_expenses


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