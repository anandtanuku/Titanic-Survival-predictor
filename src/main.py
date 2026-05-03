from fastapi import FastAPI
from src.schema import Passenger
from src.predict import predict_survival
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow all (for now)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get('/')
def home():
    return {'message : Titanic API is running'}

@app.post('/predict')
def predict(data: Passenger):
    pred, prob = predict_survival(data.model_dump())

    if pred is None:
        return {"error": prob}

    return {
        "prediction": int(pred),
        "result": "Survived" if pred == 1 else "Did not survive",
        "confidence": round(prob, 2)
    }

from typing import List

@app.post("/predict_batch")
def predict_batch(data: List[Passenger]):
    results = []

    for item in data:
        pred, prob = predict_survival(item.model_dump())

        if pred is None:
            results.append({"error": prob})
        else:
            results.append({
                "prediction": int(pred),
                "result": "Survived" if pred == 1 else "Did not survive",
                "confidence": round(prob, 2)
            })

    return {"results": results}