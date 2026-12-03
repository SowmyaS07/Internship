
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import sqlite3
import logging

from day7.database import create_tables
from day7.routers import students, messages

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)

app = FastAPI(title="Day 7 Student API")


@app.on_event("startup")
def startup():
    create_tables()
    logger.info("Database tables created")


@app.exception_handler(sqlite3.Error)
async def database_error_handler(request: Request, exc: sqlite3.Error):
    logger.exception("Database error occurred")

    return JSONResponse(
        status_code=500,
        content={"detail": "A database error occurred. Please try again."}
    )


app.include_router(
    students.router,
    prefix="/students",
    tags=["Students"]
)

app.include_router(
    messages.router,
    prefix="/messages",
    tags=["Messages"]
)


@app.get("/")
def home():
    return {"message": "Student API is running"}
