# AI-Powered Payment Fraud Detection and Risk Assessment

## Add the trained model
Download `payment_fraud_xgboost.joblib` from Colab and copy it to:
`ml-service/models/payment_fraud_xgboost.joblib`

## Install and run the Python API (Windows)
Open a terminal in `ml-service`:

```powershell
py -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Open `http://127.0.0.1:8000/docs` to test the API.

The API expects exactly the model features `Time`, `V1` through `V28`, and `Amount`.
The dataset's V1–V28 fields are anonymised. It does not provide payment purpose,
device history, or reliable location history. A model score is not proof of fraud.

Folders:
- `ml-service`: Python FastAPI and trained model
- `backend`: future Java Spring Boot service
- `frontend`: future React dashboard
- `database`: future MySQL schema
