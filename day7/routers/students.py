
from fastapi import APIRouter, Depends, HTTPException
import sqlite3

from day7.database import get_db
from day7.schemas import StudentIn, StudentOut

router = APIRouter()


# POST - Add a student
@router.post("/", response_model=StudentOut, status_code=201)
def add_student(student: StudentIn, conn: sqlite3.Connection = Depends(get_db)):
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (name, marks, department) VALUES (?, ?, ?)",
        (student.name, student.marks, student.department)
    )

    conn.commit()

    student_id = cursor.lastrowid

    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    new_student = cursor.fetchone()

    return dict(new_student)


# GET - Retrieve all students
@router.get("/", response_model=list[StudentOut])
def get_all_students(conn: sqlite3.Connection = Depends(get_db)):
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    return [dict(student) for student in students]


# GET - Retrieve one student by ID
@router.get("/{student_id}", response_model=StudentOut)
def get_student(student_id: int, conn: sqlite3.Connection = Depends(get_db)):
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return dict(student)


# PUT - Update student details
@router.put("/{student_id}", response_model=StudentOut)
def update_student(
    student_id: int,
    student: StudentIn,
    conn: sqlite3.Connection = Depends(get_db)
):
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE students SET name = ?, marks = ?, department = ? WHERE id = ?",
        (student.name, student.marks, student.department, student_id)
    )

    conn.commit()

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Student not found")

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    updated_student = cursor.fetchone()

    return dict(updated_student)


# DELETE - Delete a student
@router.delete("/{student_id}")
def delete_student(
    student_id: int,
    conn: sqlite3.Connection = Depends(get_db)
):
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student deleted successfully"}
