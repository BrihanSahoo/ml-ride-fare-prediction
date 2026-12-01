import joblib
from fastapi import FastAPI
from pydantic import BaseModel
from contextlib import asynccontextmanager
from models.ride_request_model import RideRequest
import pandas as pd


@asynccontextmanager
async def lifespan(app:FastAPI):
    app.state.model = joblib.load("/Volumes/Brihan_ssd/ride-fare-prediction/notebooks/ride_fare_model.joblib")
    app.state.feature_columns = joblib.load("/Volumes/Brihan_ssd/ride-fare-prediction/notebooks/feature_columns.joblib")
    yield
    
    
app =FastAPI(
    title='Ride Fare Prediction',
    lifespan=lifespan
)



@app.get("/")
async def root():
    return {
        "status" : "Backend service running"
    }


@app.post("/predict")
async def predict_price(request:RideRequest):
    model = app.state.model
    
    data = pd.DataFrame([request.model_dump()])
    data = pd.get_dummies(
        data,
        columns=["provider", "vehicle_type", "city"],
        dtype=int
    )
    
    data = data.reindex(
        columns=app.state.feature_columns,
        fill_value=0
    )   
    
    prediction = model.predict(data)[0]
    
    return {
        "predicted_fare": round(float(prediction), 2)
    }


