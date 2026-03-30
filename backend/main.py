from fastapi import FastAPI
from backend.predict import predict_churn

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Churn Prediction API Running"}

@app.post("/predict")
def predict(data: dict):
    return predict_churn(data)