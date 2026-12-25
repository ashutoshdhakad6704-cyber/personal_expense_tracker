from fastapi import FastAPI, HTTPException

app = FastAPI()

expenses = [
    {
        "id": 1,
        "name": "Lunch",
        "amount": 150,
        "category": "Food"
    },
    {
        "id": 2,
        "name": "Bus Ticket",
        "amount": 50,
        "category": "Travel"
    }
]


@app.get("/")
def home():
    return {"message": "Welcome to Personal Expense Tracker"}


@app.get("/expenses")
def get_expenses():
    return expenses


@app.get("/expenses/total")
def get_total():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return {"total": total}


@app.get("/expenses/{expense_id}")
def get_expense(expense_id: int):

    for expense in expenses:
        if expense["id"] == expense_id:
            return expense

    raise HTTPException(
        status_code=404,
        detail="Expense not found"
    )


@app.post("/expenses", status_code=201)
def add_expense(expense: dict):

    expense["id"] = max(
        (e["id"] for e in expenses), default=0
    ) + 1

    expenses.append(expense)

    return {
        "message": "Expense added successfully",
        "expense": expense
    }


@app.put("/expenses/{expense_id}")
def update_expense(expense_id: int, updated_expense: dict):

    for expense in expenses:
        if expense["id"] == expense_id:

            expense["name"] = updated_expense["name"]
            expense["amount"] = updated_expense["amount"]
            expense["category"] = updated_expense["category"]

            return {
                "message": "Expense updated successfully",
                "expense": expense
            }

    raise HTTPException(
        status_code=404,
        detail="Expense not found"
    )


@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):

    for expense in expenses:
        if expense["id"] == expense_id:

            expenses.remove(expense)

            return {
                "message": "Expense deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Expense not found"
    )