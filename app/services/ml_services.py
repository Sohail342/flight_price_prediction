import pandas as pd
from app.ml__models.model__loader import load_model

model = load_model()

FEATURE_NAMES = [
    "class",
    "duration",
    "days_left",
    "destination_city_Chennai",
    "destination_city_Delhi",
    "destination_city_Hyderabad",
    "destination_city_Kolkata",
    "destination_city_Mumbai",
    "airline_Air_India",
    "airline_GO_FIRST",
    "airline_Indigo",
    "airline_SpiceJet",
    "airline_Vistara",
    "source_city_Chennai",
    "source_city_Delhi",
    "source_city_Hyderabad",
    "source_city_Kolkata",
    "source_city_Mumbai",
    "departure_time_Early_Morning",
    "departure_time_Evening",
    "departure_time_Late_Night",
    "departure_time_Morning",
    "departure_time_Night",
    "arrival_time_Early_Morning",
    "arrival_time_Evening",
    "arrival_time_Late_Night",
    "arrival_time_Morning",
    "arrival_time_Night",
    "stops_encoded",
]


async def predict(features: list) -> float:
    """
    Predict the target value using the loaded model and provided features.
    
    :param features: List of feature values for prediction.
    :return: Predicted target value.
    """
    df = pd.DataFrame([features.dict(by_alias=True)], columns=FEATURE_NAMES)

    prediction = model.predict(df)
    return float(prediction[0])