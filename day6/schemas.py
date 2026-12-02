
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    session_id: str
    message: str = Field(min_length=1, max_length=100)


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatResponse(BaseModel):
    reply: str
    history: list[ChatMessage]


class StudentIn(BaseModel):
    name: str
    marks: int = Field(ge=0, le=100)
    department: str | None = None


class StudentOut(BaseModel):
    name: str
    marks: int
    department: str | None = None
