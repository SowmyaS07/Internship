
import pandas as pd
import json
import os

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Load student dataset
data = pd.read_csv("C:\\Users\\Sowmya\\Downloads\\internship\\clean.csv")


# 1. Hello World API
@app.get("/")
def home():
    return {"message": "Hello World"}


# 2. Health Check API
@app.get("/health")
def health():
    return {"status": "healthy"}


# 3. Get Student Details
@app.get("/students/{id}")
def get_student(id: int):

    if id < 0 or id >= len(data):
        return {"error": "Student not found"}

    student = data.iloc[id].to_dict()

    return student


# 4. Filter Students
@app.get("/students")
def filter_students(gender: str = None):

    if gender:
        result = data[data["gender"] == gender]
        return result.to_dict(orient="records")

    return data.to_dict(orient="records")


# 5. ChatBot Class
class ChatBot:

    def __init__(self, name):
        self.name = name
        self.history = []

    def add_message(self, role, message):
        self.history.append({
            "role": role,
            "content": message
        })

    def get_reply(self, message):

        replies = {
            "hi": "Hello!",
            "hello": "Hi! How are you?",
            "python": "Python is easy to learn!",
            "how are you": "I am fine!",
            "bye": "Goodbye!"
        }

        for key in replies:
            if key in message.lower():
                return replies[key]

        return "Sorry! I did not understand."

    def save_history(self):
        with open("chat_history.json", "w") as file:
            json.dump(self.history, file, indent=4)

    def load_history(self):
        try:
            with open("chat_history.json", "r") as file:
                self.history = json.load(file)

        except FileNotFoundError:
            self.history = []

        except json.JSONDecodeError:
            print("Invalid JSON file. Starting new history.")
            self.history = []


# Create chatbot object
bot = ChatBot("MyBot")
bot.load_history()


# 6. Chat Request Format
class ChatRequest(BaseModel):
    message: str


# 7. POST Chat API
@app.post("/chat")
def chat(request: ChatRequest):

    user_message = request.message

    bot.add_message("user", user_message)

    reply = bot.get_reply(user_message)

    bot.add_message("bot", reply)

    bot.save_history()

    return {"reply": reply}
