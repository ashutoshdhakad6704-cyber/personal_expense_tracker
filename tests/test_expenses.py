import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.main import app
from backend.database import Base, get_db


# Sample expense used in tests
sample_expense = {
    "name": "Lunch",
    "amount": 150,
    "category": "Food",
    "date": "2026-12-26"
}


# Create a temporary testing database
@pytest.fixture
def client(tmp_path):

    database_path = tmp_path / "test.db"

    engine = create_engine(
        f"sqlite:///{database_path.as_posix()}",
        connect_args={"check_same_thread": False}
    )

    TestingSession = sessionmaker(bind=engine)

    Base.metadata.create_all(bind=engine)

    def override_get_db():

        db = TestingSession()

        try:
            yield db

        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client

    finally:
        app.dependency_overrides.pop(get_db, None)
        engine.dispose()


# Test 1: Home API
def test_home(client):

    response = client.get("/")

    assert response.status_code == 200

    assert response.json()["message"] == (
        "Welcome to Personal Expense Tracker"
    )


# Test 2: Empty database
def test_empty_expenses(client):

    response = client.get("/expenses")

    assert response.status_code == 200

    assert response.json() == []


# Test 3: Add and retrieve expense
def test_add_expense(client):

    response = client.post(
        "/expenses",
        json=sample_expense
    )

    assert response.status_code == 201

    expense = response.json()["expense"]

    assert expense["name"] == "Lunch"

    assert expense["amount"] == 150

    expense_id = expense["id"]

    response = client.get(f"/expenses/{expense_id}")

    assert response.status_code == 200

    assert response.json()["name"] == "Lunch"


# Test 4: Calculate total expenses
def test_total_expenses(client):

    client.post("/expenses", json=sample_expense)

    response = client.post(
        "/expenses",
        json={
            "name": "Bus Ticket",
            "amount": 50,
            "category": "Travel",
            "date": "2026-12-26"
        }
    )

    assert response.status_code == 201

    response = client.get("/expenses/total")

    assert response.status_code == 200

    assert response.json()["total"] == 200


# Test 5: Update expense
def test_update_expense(client):

    response = client.post(
        "/expenses",
        json=sample_expense
    )

    expense_id = response.json()["expense"]["id"]

    response = client.put(
        f"/expenses/{expense_id}",
        json={
            "name": "Dinner",
            "amount": 250,
            "category": "Food",
            "date": "2026-12-26"
        }
    )

    assert response.status_code == 200

    assert response.json()["expense"]["name"] == "Dinner"

    response = client.get(f"/expenses/{expense_id}")

    assert response.json()["amount"] == 250


# Test 6: Delete expense
def test_delete_expense(client):

    response = client.post(
        "/expenses",
        json=sample_expense
    )

    expense_id = response.json()["expense"]["id"]

    response = client.delete(f"/expenses/{expense_id}")

    assert response.status_code == 200

    response = client.get(f"/expenses/{expense_id}")

    assert response.status_code == 404


# Test 7: Negative amount validation
def test_invalid_amount(client):

    invalid_expense = {
        **sample_expense,
        "amount": -100
    }

    response = client.post(
        "/expenses",
        json=invalid_expense
    )

    assert response.status_code == 422


# Test 8: Invalid date validation
def test_invalid_date(client):

    invalid_expense = {
        **sample_expense,
        "date": "2026-02-30"
    }

    response = client.post(
        "/expenses",
        json=invalid_expense
    )

    assert response.status_code == 422


# Test 9: Non-existing expense
def test_expense_not_found(client):

    response = client.get("/expenses/999")

    assert response.status_code == 404


# Test 10: Dashboard availability
def test_dashboard(client):

    response = client.get("/dashboard")

    assert response.status_code == 200

    assert "Personal Expense Tracker" in response.text