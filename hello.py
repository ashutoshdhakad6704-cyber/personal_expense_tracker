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
        "id": len(expenses) + 1,
        "name": name,
        "amount": amount,
        "category": category,
        "date": date
    }

    expenses.append(expense)
    print("Expense added successfully!")



def main():
    print("Welcome to Personal Expense Tracker!")
    expenses = []
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            print("Viewing expenses...")

        elif choice == "3":
            print("Updating expenses...")

        elif choice == "4":
            print("Deleting expenses...")

        elif choice == "5":
            print("Calculating total expenses...")

        elif choice == "6":
            print("Exiting application")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()