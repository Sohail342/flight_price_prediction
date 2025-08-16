from fastapi import APIRouter, HTTPException

from app.services.ml_services import predict
from app.schemas.prediction import PredictionRequest, PredictionResponse

router = APIRouter()

@router.post("/predict", response_model=PredictionResponse)
async def make_prediction(request: PredictionRequest) -> PredictionResponse:
    try:
        features = request
        prediction = await predict(features)
        return PredictionResponse(result=prediction)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
