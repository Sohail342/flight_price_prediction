import joblib
from pathlib import Path

BASEPATH = Path(__file__).parent / "flight_price_pipeline.pkl"

def load_model(model_path: str = BASEPATH):
    model = joblib.load(model_path)
    return model