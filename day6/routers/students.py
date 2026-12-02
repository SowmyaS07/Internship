
from fastapi import APIRouter, HTTPException
from day6.schemas import StudentIn, StudentOut

router = APIRouter()


# POST Student API
@router.post("/", response_model=StudentOut, status_code=201)
def add_student(student: StudentIn):

    return {
        "name": student.name,
        "marks": student.marks,
        "department": student.department
    }


# GET Student API
@router.get("/{student_id}")
def get_student(student_id: int):

    if student_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Invalid student ID"
        )

    if student_id > 100:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "student_id": student_id,
        "message": "Student found successfully"
    }
