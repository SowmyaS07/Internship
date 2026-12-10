# 🤖 Day 13 – AI Chatbot with Gemini

### ✨ Bringing Conversations to Life with Generative AI

A simple yet powerful AI chatbot built using **FastAPI** and **Google Gemini API**. This project explores how Large Language Models (LLMs) can understand user messages, generate intelligent responses, and maintain conversation history.

---

## 🚀 Project Highlights

- 💬 **AI-Powered Conversations** – Generate natural responses using Gemini.
- 🧠 **Conversation Memory** – Maintain chat history using SQLite.
- ⚡ **Real-Time Streaming** – Display AI responses as they are generated.
- 🎯 **Custom System Prompt** – Guide the chatbot's personality and response style.
- 🔐 **Secure API Configuration** – Store API keys in environment variables.
- 🛡️ **Error Handling** – Handle API failures gracefully.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend API development |
| Google Gemini API | AI response generation |
| SQLite | Conversation history storage |
| Pydantic | Request validation |
| HTML | Chat interface |
| python-dotenv | Environment variable management |

## 📂 Project Structure

```text
day13/
│
├── main.py          # FastAPI application and endpoints
├── llm_service.py   # Gemini API integration
├── database.py      # SQLite chat history
├── schemas.py       # Request validation
├── index.html       # Chat interface
├── .env             # API key (not committed)
├── .env.example     # Environment variable template
└── requirements.txt
```

## ⚙️ Getting Started

**1. Install dependencies**

```bash
uv pip install fastapi uvicorn python-dotenv google-genai
```

**2. Configure your API key**

Create a `.env` file inside the `day13` folder:

```env
GEMINI_API_KEY=your_api_key_here
```

**3. Start the application**

Run this command from the internship project root:

```bash
.\day1\.venv\Scripts\python.exe -m uvicorn day13.main:app --reload
```

**4. Open the chatbot**

Visit:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Opens the chatbot interface |
| POST | `/chat` | Generates an AI response |
| POST | `/chat/stream` | Streams the AI response |

## 💡 What I Learned

- Understanding the fundamentals of Generative AI and LLMs.
- Integrating an external LLM API into a Python application.
- Working with system prompts and conversation history.
- Implementing streaming responses.
- Connecting FastAPI with SQLite.
- Managing API keys securely using environment variables.

---

### 🌱 From Rule-Based Chatbots to Generative AI

This project marks a step forward in understanding how modern AI applications transform simple user inputs into meaningful, context-aware conversations.

**Day 13 | Internship Learning Journey** 🚀