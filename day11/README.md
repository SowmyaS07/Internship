# Day 11 – Unsupervised Learning, ML Pipelines and Model Deployment

## Overview

This project demonstrates machine learning model training, pipeline creation, model saving and deployment using FastAPI.

The Iris dataset is used to train a Random Forest classification model that predicts the species of a flower based on its measurements.

## Topics Covered

- K-Means Clustering
- Elbow Method
- Feature Scaling using StandardScaler
- Scikit-learn Pipeline
- Saving and Loading Models using Joblib
- Model Deployment
- FastAPI and API Endpoints
- Pydantic Input Validation
- Model Versioning

## Project Structure

```text
day11/
│
├── train_model.py
├── main.py
├── model.joblib
└── README.md
```

## Technologies Used

- Python
- Scikit-learn
- Pandas
- FastAPI
- Uvicorn
- Joblib
- Pydantic

## Implementation

### 1. Model Training

- Loaded the Iris dataset using Scikit-learn.
- Split the dataset into training and testing sets.
- Created a Pipeline using StandardScaler and Random Forest Classifier.
- Trained the model.
- Evaluated its accuracy.

### 2. Model Saving

Used Joblib to save the trained model as `model.joblib`.

### 3. Model Deployment

Created a FastAPI application to make the trained model accessible through an API.

### 4. API Development

Created a POST `/predict` endpoint that:

- Accepts four flower measurements.
- Validates input using Pydantic.
- Predicts the flower species.
- Returns the prediction, confidence and model version.

## How to Run

### Step 1: Install Dependencies

```bash
uv pip install fastapi uvicorn scikit-learn pandas joblib
```

### Step 2: Train the Model

```bash
python day11/train_model.py
```

### Step 3: Start the FastAPI Server

```bash
python -m uvicorn day11.main:app --reload
```

### Step 4: Test the API

Open the following URL in your browser:

http://127.0.0.1:8000/docs

Use the POST `/predict` endpoint to test flower predictions.

## Sample Input

```json
{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}
```

## Sample Output

```json
{
  "prediction": "setosa",
  "confidence": 0.95,
  "model_version": "1.0"
}
```

*The confidence value is an illustrative example; actual output may differ.*

## Conclusion

Successfully trained and deployed a machine learning classification model using Scikit-learn and FastAPI. The model can receive input through an API endpoint and return predictions in JSON format.