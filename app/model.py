import joblib

def load_model():
    model = joblib.load("model/house_price_model.pkl")
    return model