
from pydantic import BaseModel, Field


class StudentIn(BaseModel):
    name: str = Field(min_length=2)
    marks: int = Field(ge=0, le=100)
    department: str


class StudentOut(BaseModel):
    id: int
    name: str
    marks: int
    department: str


class MessageIn(BaseModel):
    session_id: str
    message: str = Field(min_length=1)


class MessageOut(BaseModel):
    id: int
    session_id: str
    message: str
    created_at: str
