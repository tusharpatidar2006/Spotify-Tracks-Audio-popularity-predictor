import pandas as pd

from fastapi import APIRouter

from app.schemas.prediction import TrackFeatures
from app.services.predictor import predictor


router = APIRouter()


@router.get("/health")
def health_check():

    return {
        "status": "healthy"
    }


@router.post("/predict")
def predict(track: TrackFeatures):

    data = pd.DataFrame(
        [track.model_dump()]
    )

    result = predictor.predict(data)

    return result