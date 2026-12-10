
import joblib

from pathlib import Path
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


# Step 1: Load Model at Startup

model = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global model

    model_path = Path(__file__).resolve().parent / "spam_model.joblib"
    model = joblib.load(model_path)

    print("Spam classification model loaded!")

    yield


# Step 2: Create FastAPI Application

app = FastAPI(
    title="SMS Spam Classifier API",
    lifespan=lifespan
)


# Step 3: Define Input Schema

class MessageInput(BaseModel):
    message: str = Field(min_length=1, max_length=5000)


# Step 4: Create Classification Endpoint

@app.post("/classify-text")
def classify_text(data: MessageInput):

    if not data.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    # Make Prediction
    prediction = model.predict([data.message])[0]

    # Get Prediction Probability
    probabilities = model.predict_proba([data.message])[0]

    confidence = float(max(probabilities))

    # Return Response
    return {
        "message": data.message,
        "prediction": prediction,
        "tag": "spam" if prediction == "spam" else "normal",
        "confidence": round(confidence, 3),
        "model_version": "1.0"
    }
