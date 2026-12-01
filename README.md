
# 🚖 Ride Fare ML

A machine learning project that predicts ride fares using **XGBoost** and **FastAPI**.

## 🛠️ Tech Stack
- Python
- Pandas, NumPy, Scikit-learn
- XGBoost
- FastAPI
- Joblib

## ✨ Features
- Ride fare prediction using XGBoost
- Feature engineering and categorical encoding
- REST API for real-time predictions
- Model persistence using Joblib

## 🚀 Run Locally

```bash
git clone https://github.com/BrihanSahoo/ml-ride-fare-prediction.git
cd ride-fare-ml-api

pip install -r requirements.txt
uvicorn backend.main:app --reload
```

## 📖 API Documentation

Once the server is running, visit:

http://127.0.0.1:8000/docs

## 🤖 Model

Predicts ride fares using distance, duration, time, provider, vehicle type, and city.
