
import joblib

from fastapi import FastAPI
from pydantic import BaseModel, Field
from contextlib import asynccontextmanager


# Step 1: Load Model when server starts
model = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global model
    model = joblib.load("day11/model.joblib")
    print("Model loaded successfully!")
    yield


# Step 2: Create FastAPI Application
app = FastAPI(lifespan=lifespan)


# Step 3: Define Input Schema
class FlowerInput(BaseModel):
    sepal_length: float = Field(gt=0)
    sepal_width: float = Field(gt=0)
    petal_length: float = Field(gt=0)
    petal_width: float = Field(gt=0)


# Step 4: Create Prediction Endpoint
@app.post("/predict")
def predict(data: FlowerInput):

    input_data = [[
        data.sepal_length,
        data.sepal_width,
        data.petal_length,
        data.petal_width
    ]]

    prediction = model.predict(input_data)[0]
    probabilities = model.predict_proba(input_data)[0]

    species = ["setosa", "versicolor", "virginica"]

    return {
        "prediction": species[prediction],
        "confidence": round(float(probabilities[prediction]), 3),
        "model_version": "1.0"
    }
