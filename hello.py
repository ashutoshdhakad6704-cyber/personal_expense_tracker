def show_menu():
    print("================================")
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
    print("Welcome to Personal Expense Tracker!")
    while True:
        show_menu()
        choice = input("Enter you choice: ")

        if choice == "1":
            print("Adding expense...")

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