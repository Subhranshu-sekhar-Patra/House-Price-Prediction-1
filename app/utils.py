import numpy as np
from app.schema import HouseFeatures

def preprocess(data: HouseFeatures):
    return np.array([[ 
        data.area,
        data.bedrooms,
        data.bathrooms,
        data.location_score,
        data.distance_to_city
    ]])