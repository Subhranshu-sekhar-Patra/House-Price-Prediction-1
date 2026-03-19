from fastapi import FastAPI, Response
from app.schema import HouseFeatures, PredictionResponse
from app.model import load_model
from app.utils import preprocess

app = FastAPI(title="House Price Prediction API")

@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    return Response(content=b"", media_type="image/x-icon")

model = load_model()

@app.get("/")
def home():
    return {"message": "API is running"}

@app.post("/predict", response_model=PredictionResponse)
def predict(data: HouseFeatures):
    processed = preprocess(data)
    prediction = model.predict(processed)[0]

    return PredictionResponse(predicted_price=prediction)



@app.get("/")
def read_root():
    return {"message": "House Price Prediction API is running"}
