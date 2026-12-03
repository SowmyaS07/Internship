
import pytest
from fastapi.testclient import TestClient

from day7.main import app
from day7.database import get_db, create_tables, get_connection


@pytest.fixture
def client(tmp_path):
    test_db = tmp_path / "test_students.db"

    create_tables(test_db)

    def override_get_db():
        conn = get_connection(test_db)

        try:
            yield conn
        finally:
            conn.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


# Test 1 - Add student
def test_add_student(client):
    response = client.post(
        "/students/",
        json={
            "name": "Arun",
            "marks": 85,
            "department": "CSE"
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Arun"


# Test 2 - Get all students
def test_get_students(client):
    client.post(
        "/students/",
        json={
            "name": "Arun",
            "marks": 85,
            "department": "CSE"
        }
    )

    response = client.get("/students/")

    assert response.status_code == 200
    assert len(response.json()) == 1


# Test 3 - Get student by ID
def test_get_student_by_id(client):
    add_response = client.post(
        "/students/",
        json={
            "name": "Priya",
            "marks": 90,
            "department": "IT"
        }
    )

    student_id = add_response.json()["id"]

    response = client.get(f"/students/{student_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Priya"


# Test 4 - Student not found
def test_student_not_found(client):
    response = client.get("/students/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Student not found"


# Test 5 - Validation error
def test_invalid_marks(client):
    response = client.post(
        "/students/",
        json={
            "name": "Arun",
            "marks": 150,
            "department": "CSE"
        }
    )

    assert response.status_code == 422


# Test 6 - Update student
def test_update_student(client):
    add_response = client.post(
        "/students/",
        json={
            "name": "Arun",
            "marks": 85,
            "department": "CSE"
        }
    )

    student_id = add_response.json()["id"]

    response = client.put(
        f"/students/{student_id}",
        json={
            "name": "Arun",
            "marks": 95,
            "department": "CSE"
        }
    )

    assert response.status_code == 200
    assert response.json()["marks"] == 95


# Test 7 - Delete student
def test_delete_student(client):
    add_response = client.post(
        "/students/",
        json={
            "name": "Arun",
            "marks": 85,
            "department": "CSE"
        }
    )

    student_id = add_response.json()["id"]

    response = client.delete(f"/students/{student_id}")

    assert response.status_code == 200

    get_response = client.get(f"/students/{student_id}")

    assert get_response.status_code == 404
