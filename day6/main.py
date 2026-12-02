
import os
from dotenv import load_dotenv

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware

from day6.routers import students, chat

# Load environment variables
load_dotenv("day6/.env")

bot_name = os.getenv("BOT_NAME", "MyBot")
frontend_url = os.getenv("FRONTEND_URL", "http://localhost:3000")

app = FastAPI(title="Day 6 API")


# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[frontend_url],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Include Routers
app.include_router(
    students.router,
    prefix="/students",
    tags=["Students"]
)

app.include_router(
    chat.router,
    tags=["Chat"]
)


# Home API
@app.get("/")
def home():
    return {"message": "Day 6 API is running"}


# Normal Function
@app.get("/normal")
def normal_api():
    return {"message": "Normal function"}


# Async Function
@app.get("/async")
async def async_api():
    return {"message": "Async function"}


# Dependency Function
def get_user():
    return "Sowmya"


# Dependency Injection
@app.get("/profile")
def profile(user: str = Depends(get_user)):
    return {"username": user, "bot": bot_name}
