from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select, func

from backend.database import engine, Base, get_db
from backend.models import ExpenseModel
from backend.schemas import Expense


Base.metadata.create_all(bind=engine)

app = FastAPI()
FRONTEND_DIR = Path(__file__).parent.parent / "frontend"

app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR),
    name="static"
)


@app.get("/dashboard", include_in_schema=False)
def dashboard():
    return FileResponse(FRONTEND_DIR / "index.html")


def to_dict(expense):
    return {
        "id": expense.id,
        "name": expense.name,
        "amount": expense.amount,
        "category": expense.category,
        "date": expense.date
    }


@app.get("/")
def home():
    return {"message": "Welcome to Personal Expense Tracker"}


@app.get("/expenses")
def get_expenses(db: Session = Depends(get_db)):

    expenses = db.scalars(
        select(ExpenseModel)
    ).all()

    return [to_dict(expense) for expense in expenses]


@app.get("/expenses/total")
def get_total(db: Session = Depends(get_db)):

    total = db.scalar(
        select(func.sum(ExpenseModel.amount))
    )

    return {"total": total or 0}


@app.get("/expenses/{expense_id}")
def get_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):

    expense = db.get(ExpenseModel, expense_id)

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return to_dict(expense)


@app.post("/expenses", status_code=201)
def add_expense(
    expense: Expense,
    db: Session = Depends(get_db)
):

    new_expense = ExpenseModel(
        **expense.model_dump()
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return {
        "message": "Expense added successfully",
        "expense": to_dict(new_expense)
    }


@app.put("/expenses/{expense_id}")
def update_expense(
    expense_id: int,
    updated_expense: Expense,
    db: Session = Depends(get_db)
):

    expense = db.get(ExpenseModel, expense_id)

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    expense.name = updated_expense.name
    expense.amount = updated_expense.amount
    expense.category = updated_expense.category
    expense.date = updated_expense.date

    db.commit()
    db.refresh(expense)

    return {
        "message": "Expense updated successfully",
        "expense": to_dict(expense)
    }


@app.delete("/expenses/{expense_id}")
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):

    expense = db.get(ExpenseModel, expense_id)

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    db.delete(expense)
    db.commit()

    return {
        "message": "Expense deleted successfully"
    }