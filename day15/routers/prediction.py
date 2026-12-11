
from fastapi import APIRouter

from day15.schemas import PredictionRequest
from day15.services.ml import predict_sentiment


router = APIRouter()


@router.post("/predict")
def predict(request: PredictionRequest):

    sentiment = predict_sentiment(request.text)

    return {
        "text": request.text,
        "sentiment": sentiment
    }
