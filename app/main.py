from fastapi import FastAPI
from app.api.v1 import prediction

app = FastAPI()

app.include_router(prediction.router, prefix="/api/v1", tags=["prediction"])