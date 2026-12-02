# Day 6 – Pydantic, Validation, Routers, Async & CORS 🚀

## 📌 Overview

Day 6 focused on learning advanced FastAPI concepts, including Pydantic validation, response models, HTTP exceptions, API routers, asynchronous functions, dependency injection, session management, CORS middleware, and environment variables.

## 🎯 Topics Covered

1. **Pydantic BaseModel** – Creating request and response schemas.
2. **Field Validation** – Using `min_length`, `max_length`, `ge`, and `le`.
3. **Optional Fields** – Handling optional values and default values.
4. **Response Models** – Using `response_model` and HTTP status codes.
5. **HTTPException** – Handling errors such as 400 and 404.
6. **APIRouter** – Separating APIs into different files.
7. **Async and Sync Functions** – Understanding `async def` and `def`.
8. **Dependency Injection** – Using `Depends()`.
9. **Session Management** – Storing chat conversations using Python dictionaries.
10. **CORS Middleware** – Allowing communication between frontend and backend.
11. **Environment Variables** – Managing settings using `.env`.

## 🛠️ Practical Implementation

### 1. Student API

- Created `StudentIn` and `StudentOut` Pydantic models.
- Validated student marks between 0 and 100.
- Used optional department fields.
- Implemented POST and GET student endpoints.
- Added HTTPException for invalid and unavailable student IDs.

### 2. Chat API

- Created `ChatRequest` and `ChatResponse` models.
- Implemented a chat endpoint.
- Used session IDs to maintain separate conversations.
- Stored conversation history using an in-memory dictionary.
- Implemented GET and DELETE endpoints for chat history.

### 3. API Routing

Separated the application into individual router files:

- `routers/students.py`
- `routers/chat.py`

Connected the routers to the main FastAPI application using `include_router()`.

### 4. Async and Dependency Injection

- Implemented normal and asynchronous API endpoints.
- Created a reusable dependency function using `Depends()`.

### 5. CORS and Environment Configuration

- Configured `CORSMiddleware`.
- Managed bot name and frontend URL using `.env`.

## 📂 Project Structure

```text
day6/
│
├── main.py
├── schemas.py
├── .env
│
└── routers/
    ├── __init__.py
    ├── chat.py
    └── students.py
```

## 🧪 API Testing

Tested the APIs using FastAPI Swagger UI.

Swagger URL: `http://127.0.0.1:8000/docs`

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Home API |
| GET | `/normal` | Normal function |
| GET | `/async` | Async function |
| GET | `/profile` | Dependency injection |
| POST | `/students/` | Add student |
| GET | `/students/{student_id}` | Get student |
| POST | `/chat` | Send chat message |
| GET | `/history/{session_id}` | Retrieve chat history |
| DELETE | `/history/{session_id}` | Delete chat history |

## 💡 Key Learnings

- How to validate incoming API data using Pydantic.
- How to organize a FastAPI application using routers.
- How to handle API errors using HTTPException.
- How asynchronous functions work in FastAPI.
- How to reuse common logic using dependency injection.
- How to manage multiple chat sessions.
- How to enable frontend-backend communication using CORS.

## 🏁 Conclusion

Successfully learned and implemented important FastAPI concepts, including validation, routing, session management