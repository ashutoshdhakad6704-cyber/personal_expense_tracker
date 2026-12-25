from datetime import datetime
import math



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
