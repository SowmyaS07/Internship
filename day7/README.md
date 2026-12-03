# Day 7 – Databases with FastAPI & API Testing

## Overview

On Day 7 of my internship, I learned how to integrate SQLite databases with FastAPI and build REST APIs to perform CRUD operations.

I also explored Pydantic validation, parameterized SQL queries, database dependency injection, and API testing using Pytest and FastAPI TestClient.

## Technologies Used

- Python
- FastAPI
- SQLite
- Pydantic
- Pytest
- HTTPX
- Uvicorn
- Git & GitHub

## Topics Covered

### 1. Relational Database Basics
- Tables, rows, and columns
- Primary keys
- SQL commands:
  - CREATE
  - INSERT
  - SELECT
  - UPDATE
  - DELETE

### 2. SQLite with Python
- Connected Python to SQLite using the `sqlite3` module.
- Created database tables.
- Inserted, retrieved, updated, and deleted records.

### 3. Parameterized Queries
Used `?` placeholders in SQL queries to safely pass values and help prevent SQL injection.

### 4. FastAPI CRUD Operations

Implemented the following student management endpoints:

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/students/` | Add a student |
| GET | `/students/` | Retrieve all students |
| GET | `/students/{student_id}` | Retrieve a student by ID |
| PUT | `/students/{student_id}` | Update student details |
| DELETE | `/students/{student_id}` | Delete a student |

### 5. Pydantic Validation
Used Pydantic models to validate incoming student data.

- Student name must contain at least 2 characters.
- Marks must be between 0 and 100.
- Used request and response schemas.

### 6. Database Dependency Injection
Used FastAPI's `Depends()` to provide a database connection for each request and close it after use.

### 7. Chat Message Storage
Created a messages table in SQLite to store chat messages with session IDs and timestamps.

### 8. API Testing
Used Pytest and FastAPI TestClient to test the API.

Test cases include:
- Adding a student.
- Retrieving all students.
- Retrieving a student by ID.
- Handling a student not found (404).
- Handling invalid marks (422).
- Updating student details.
- Deleting a student.

### 9. Logging and Error Handling
- Used Python logging to record database errors.
- Implemented HTTPException for friendly 404 responses.
- Added a database error handler.

## Project Structure

```text
day7/
│
├── main.py
├── database.py
├── schemas.py
├── students.db
│
├── routers/
│   ├── __init__.py
│   ├── students.py
│   └── messages.py
│
└── tests/
    ├── __init__.py
    └── test_students.py
```

## Running the Application

Start the FastAPI server:

```bash
uvicorn day7.main:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Running Tests

Execute the test cases using:

```bash
pytest day7/tests -v
```

## Learning Outcome

Through this task, I gained practical experience in:

- Working with relational databases using SQLite.
- Integrating databases with FastAPI.
- Building RESTful CRUD APIs.
- Validating data using Pydantic.
- Using parameterized SQL queries.
- Managing database connections using dependency injection.
- Testing APIs using Pytest and TestClient.
- Handling errors and logging database operations.

**Day 7 Outcome:** Built a Student CRUD REST API using FastAPI and SQLite, along with database-backed chat message storage and automated API tests.