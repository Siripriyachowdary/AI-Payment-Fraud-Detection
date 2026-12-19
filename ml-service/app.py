from pathlib import Path
from typing import Any
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "payment_fraud_xgboost.joblib"
FEATURE_COLUMNS = ["Time"] + [f"V{i}" for i in range(1, 29)] + ["Amount"]

app = FastAPI(title="Payment Fraud Detection ML API", version="1.0.0")
model = None

class Transaction(BaseModel):
    features: dict[str, float] = Field(..., description="Time, V1...V28 and Amount")

@app.on_event("startup")
def load_model():
    global model
    if MODEL_PATH.exists():
        model = joblib.load(MODEL_PATH)

@app.get("/")
def home():
    return {"message": "Payment Fraud Detection ML API", "model_loaded": model is not None, "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": model is not None}

@app.post("/predict")
def predict(transaction: Transaction) -> dict[str, Any]:
    if model is None:
        raise HTTPException(503, "Model missing: add payment_fraud_xgboost.joblib to ml-service/models/")
    missing = [c for c in FEATURE_COLUMNS if c not in transaction.features]
    extra = [c for c in transaction.features if c not in FEATURE_COLUMNS]
    if missing or extra:
        raise HTTPException(422, {"missing_features": missing, "unexpected_features": extra})
    row = pd.DataFrame([[transaction.features[c] for c in FEATURE_COLUMNS]], columns=FEATURE_COLUMNS)
    probability = float(model.predict_proba(row)[0, 1])
    score = round(probability * 100, 2)
    level = "LOW" if score < 30 else "MEDIUM" if score < 70 else "HIGH"
    return {
        "fraud_probability": round(probability, 6),
        "risk_score": score,
        "risk_level": level,
        "notice": "Model estimate from anonymised dataset features; not proof of unauthorised payment."
    }
