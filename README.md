# Personal Expense Tracker

A full-stack expense management application built with Python, FastAPI, SQLite, HTML, CSS and Vanilla JavaScript.

I started this project as a Python command-line application to practise programming fundamentals. I gradually added a REST API, database, responsive web interface, automated testing and cloud deployment to learn how a complete application is built and shipped.

## Live demo

- [Expense Tracker Dashboard](https://personal-expense-tracker-3e4m.onrender.com/dashboard)
- [API Documentation (Swagger UI)](https://personal-expense-tracker-3e4m.onrender.com/docs)

> This is a learning demo. It has no user authentication, so use fictional expense data only. The free Render service may take a moment to wake up and may reset its local SQLite data when it restarts or redeploys.

## Features

- Add, view, update and delete expenses (CRUD)
- Track expense names, amounts (INR), categories and dates
- Calculate total expenses and transaction counts
- Search expenses and filter by category or month
- Visualise category-wise spending with responsive bar charts
- Validate API requests using Pydantic
- Store expenses locally using SQLite and SQLAlchemy
- Automated API tests with pytest and FastAPI TestClient
- Continuous integration using GitHub Actions

## Technology stack

| Layer | Technology |
| --- | --- |
| Frontend | HTML5, CSS3, Vanilla JavaScript, Fetch API |
| Backend | Python, FastAPI, Uvicorn |
| Data validation | Pydantic |
| Database and ORM | SQLite, SQLAlchemy |
| Testing | pytest, HTTPX |
| Version control and CI | Git, GitHub, GitHub Actions |
| Hosting | Render |

## Architecture

```mermaid
flowchart LR
    A[HTML / CSS / JavaScript] <-->|HTTP / JSON| B[FastAPI]
    B --> C[Pydantic validation]
    B <--> D[SQLAlchemy]
    D <--> E[(SQLite)]
```

## Project structure

```text
personal_expense_tracker/
├── backend/
│   ├── main.py              # API endpoints and static frontend
│   ├── database.py          # Database connection and sessions
│   ├── models.py            # SQLAlchemy model
│   └── schemas.py           # Pydantic schema
├── frontend/
│   ├── index.html           # Dashboard
│   ├── style.css            # Responsive styling
│   └── script.js            # API calls, CRUD and analytics
├── tests/
│   └── test_expenses.py     # Automated API tests
├── .github/workflows/ci.yml # CI workflow
├── hello.py                 # Original CLI entry point
├── expenses.py              # Original CLI operations
├── validators.py            # Original CLI validation
├── storage.py               # Original CLI JSON storage
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
└── README.md
```

The web app and CLI use separate storage. Local expense files are excluded from version control.

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/ashutoshdhakad6704-cyber/personal_expense_tracker.git
cd personal_expense_tracker
```

### 2. Create a virtual environment

Python 3.14 is configured in the CI workflow.

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the application

From the project root:

```bash
python -m uvicorn backend.main:app --reload
```

- Dashboard: http://127.0.0.1:8000/dashboard
- Swagger UI: http://127.0.0.1:8000/docs
- API root: http://127.0.0.1:8000/

The local database is created automatically at `backend/expenses.db`.

To run the original command-line version instead:

```bash
python hello.py
```

## REST API

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Welcome response |
| GET | `/expenses` | List expenses |
| GET | `/expenses/total` | Calculate total spending |
| GET | `/expenses/{expense_id}` | Retrieve an expense |
| POST | `/expenses` | Create an expense |
| PUT | `/expenses/{expense_id}` | Update an expense |
| DELETE | `/expenses/{expense_id}` | Delete an expense |

Example POST or PUT request body:

```json
{
  "name": "Lunch",
  "amount": 150,
  "category": "Food",
  "date": "2026-12-26"
}
```

The API validates required fields, positive amounts and dates. Invalid input returns a validation error, while missing expense IDs return HTTP 404.

## Automated testing

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

Tests cover CRUD operations, totals, invalid inputs, missing records and dashboard availability. Each test uses a separate temporary SQLite database so test requests do not modify real expense records.

GitHub Actions runs the test suite on pushes and pull requests targeting the main branch.

## Deployment

The application is hosted on Render as a Python web service.

| Setting | Value |
| --- | --- |
| Branch | main |
| Build command | `pip install -r requirements.txt` |
| Start command | `uvicorn backend.main:app --host 0.0.0.0 --port $PORT` |

## Future improvements

- User authentication and user-specific expense records
- PostgreSQL for persistent cloud storage
- Precise monetary amounts using decimals or integer minor units
- Backend filtering and pagination
- Browser-level frontend testing
- Docker containerisation

## What I learned

Python programming, modular code, REST APIs, HTTP methods, validation, database integration, DOM manipulation, asynchronous JavaScript, automated testing, Git and GitHub, CI workflows and cloud deployment.

Feedback and suggestions are welcome!
