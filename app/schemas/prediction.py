from pydantic import BaseModel, Field

class PredictionRequest(BaseModel):
    class_: int = Field(..., alias="class") 
    duration: float
    days_left: int
    destination_city_Chennai: int
    destination_city_Delhi: int
    destination_city_Hyderabad: int
    destination_city_Kolkata: int
    destination_city_Mumbai: int
    airline_Air_India: int
    airline_GO_FIRST: int
    airline_Indigo: int
    airline_SpiceJet: int
    airline_Vistara: int
    source_city_Chennai: int
    source_city_Delhi: int
    source_city_Hyderabad: int
    source_city_Kolkata: int
    source_city_Mumbai: int
    departure_time_Early_Morning: int
    departure_time_Evening: int
    departure_time_Late_Night: int
    departure_time_Morning: int
    departure_time_Night: int
    arrival_time_Early_Morning: int
    arrival_time_Evening: int
    arrival_time_Late_Night: int
    arrival_time_Morning: int
    arrival_time_Night: int
    stops_encoded: int

    class Config:
        validate_by_name = True

    
    
class PredictionResponse(BaseModel):
    price: float