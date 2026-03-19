from pydantic import BaseModel

class HouseFeatures(BaseModel):
    area: float
    bedrooms: int
    bathrooms: int
    location_score: float
    distance_to_city: float

class PredictionResponse(BaseModel):
    predicted_price: float