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

# AI-Powered Payment Fraud Detection and Risk Assessment

An intelligent payment fraud detection system that uses an XGBoost machine learning model to estimate the probability of fraudulent transactions and classify their risk levels.

## Project Overview

The goal of this project is to develop a machine-learning-based payment fraud detection system that analyses transaction features and generates a fraud probability score.

The system uses an XGBoost classifier and exposes predictions through a REST API developed using FastAPI.

**Key features**
- Machine learning-based fraud probability prediction.
- Transaction risk classification: Low, Medium and High.
- REST API for model inference.
- Input validation for transaction features.
- Health-check endpoint to monitor API and model availability.

## Technology Stack

| Component | Technology |
|---|---|
| Machine Learning | XGBoost |
| Programming Language | Python |
| API Framework | FastAPI |
| Data Processing | Pandas |
| ML Utilities | Scikit-learn |
| Model Serialization | Joblib |
| API Server | Uvicorn |
| Planned Frontend | React.js |
| Planned Backend | Java Spring Boot |
| Planned Database | MySQL |

## System Architecture

```text
             Transaction Input
                    |
                    v
             FastAPI REST API
                    |
                    v
             Input Validation
                    |
                    v
          Trained XGBoost Model
                    |
                    v
          Fraud Probability Score
                    |
                    v
             Risk Classification
                    |
                    v
          Prediction API Response
```

## Project Structure

```text
AI-Payment-Fraud-Detection/
|
|-- ml-service/
|   |-- app.py
|   |-- requirements.txt
|   |-- models/
|       |-- payment_fraud_xgboost.joblib
|
|-- backend/
|   |-- README.md
|
|-- frontend/
|   |-- README.md
|
|-- database/
|   |-- README.md
|
|-- .gitignore
|-- README.md
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API information |
| GET | /health | Checks API and model status |
| POST | /predict | Predicts transaction fraud probability |

## Installation and Execution

1. Clone the repository:

```bash
git clone https://github.com/Siripriyachowdary/AI-Payment-Fraud-Detection.git
```

2. Navigate to the ML service:

```bash
cd AI-Payment-Fraud-Detection/ml-service
```

3. Create a virtual environment:

```bash
py -m venv .venv
```

4. Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

6. Start the API:

```bash
uvicorn app:app --reload
```

7. Open the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## Machine Learning Model

The system uses an XGBoost classifier trained on transaction features.

The API expects 30 numerical features:

- Time
- V1 through V28
- Amount

The model generates a fraud probability, which is converted into a percentage-based risk score.

Current risk classification:

- LOW: Below 30%
- MEDIUM: 30% to below 70%
- HIGH: 70% and above

These are the current application thresholds, not independently validated business risk thresholds.

## Model Evaluation

Model evaluation metrics will be documented after verifying the actual test-set results.

Metrics to include:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- ROC-AUC

## Project Limitations

The V1–V28 features are anonymised dataset variables. They do not directly describe customer identity, device history or merchant information.

The prediction is a model estimate and must not be treated as proof of fraudulent activity.

## Future Enhancements

- Develop a React-based transaction monitoring dashboard.
- Integrate a Java Spring Boot backend.
- Add MySQL database support.
- Add transaction history and reporting.
- Implement automated testing.
- Add model monitoring and deployment.

## Author

Developed as a machine learning and backend API portfolio project.
