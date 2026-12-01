# 🚀 Day 5 – Student Management API using FastAPI

<p align="center">
  <strong>Building REST APIs with Python, FastAPI and Uvicorn</strong>
</p>

---

## 📌 Project Overview

This project focuses on learning and implementing **REST API development using FastAPI**. It includes creating API endpoints to retrieve student information, filter student records, check application health, and integrate a rule-based chatbot.

## 🎯 Objectives

- Understand API and REST API concepts.
- Learn HTTP methods: GET and POST.
- Build REST APIs using FastAPI.
- Implement path and query parameters.
- Handle JSON request bodies.
- Integrate an existing chatbot with FastAPI.
- Test API endpoints using Swagger UI.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | API development |
| Uvicorn | Runs the API server |
| Pandas | Student dataset handling |
| Pydantic | Request data validation |
| JSON | Data exchange and chat history |
| CSV | Student data storage |

## 📂 Project Structure

```text
internship/
│
├── day4/
│   └── clean.csv
│
└── day5/
    ├── main.py
    └── README.md
```

## ✨ Features Implemented

### 1️⃣ Hello World API
- **Endpoint:** `/`
- **Method:** GET
- Returns a welcome message.

### 2️⃣ Health Check API
- **Endpoint:** `/health`
- **Method:** GET
- Checks whether the application is running successfully.

### 3️⃣ Get Student Details
- **Endpoint:** `/students/{id}`
- **Method:** GET
- Retrieves an individual student's details using a path parameter.
- Uses the CSV row position as the student ID.

### 4️⃣ Filter Students
- **Endpoint:** `/students`
- **Method:** GET
- Filters student records using a query parameter.

**Example:**
`/students?gender=female`

### 5️⃣ Chatbot Integration
- **Endpoint:** `/chat`
- **Method:** POST
- Accepts user messages in JSON format.
- Generates responses using the existing rule-based chatbot.
- Stores conversation history in a JSON file.

**Sample Request:**
```json
{
    "message": "hello"
}
```

**Sample Response:**
```json
{
    "reply": "Hi! How are you?"
}
```

## 🌐 API Endpoints Summary

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Hello World |
| GET | `/health` | Check API status |
| GET | `/students/{id}` | Get student details |
| GET | `/students` | Filter students |
| POST | `/chat` | Chatbot interaction |

## 🧪 API Testing

All API endpoints were tested using **FastAPI Swagger UI**.

- Swagger UI: `/docs`
- ReDoc: `/redoc`

Swagger UI provides an interactive interface to execute API requests and view responses.

## 📚 Key Concepts Learned

- API and REST API fundamentals.
- HTTP request and response cycle.
- GET and POST methods.
- Path parameters and query parameters.
- JSON request and response handling.
- Data validation using Pydantic.
- API testing using Swagger UI.
- Integrating an existing Python chatbot into an API.

## 🏁 Conclusion

Successfully developed a Student Management REST API using FastAPI and integrated a rule-based chatbot. This practical provided hands-on experience in API development, routing, data handling, and backend communication.

---

<p align="center">
  **✨ Day 5 Completed – Learning FastAPI, One API at a Time! ✨**
</p>