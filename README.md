# Churn Detection API

A FastAPI project that predicts whether a bank customer is likely to leave using trained Random Forest and XGBoost models.

## Features

- REST API built with FastAPI
- Two prediction endpoints:
  - `/predict/forest` - Random Forest model
  - `/predict/xgb` - XGBoost model
- API key authentication
- Interactive API documentation at `/docs`
- Saved preprocessing pipeline and machine learning models

## Project Structure

```text
.
|-- main.py                 # FastAPI application and routes
|-- requirements.txt        # Python dependencies
|-- data/                   # Training data
|-- models/                 # Saved preprocessor and trained models
|-- notebooks/              # Model training notebook
|-- utils/
|   |-- config.py           # Environment variables and model loading
|   |-- CustomerData.py     # Prediction input schema
|   `-- inference.py        # Prediction logic
`-- README.md
```

## Requirements

- Python 3.9 or newer
- A virtual environment is recommended

## Setup

1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

2. Install the dependencies:

```powershell
pip install -r requirements.txt
```

3. Create a `.env` file in the project root:

```env
APP_NAME=Churn-Detection
VERSION=1.0
SECRET_KEY_TOKEN=your-secret-api-key
```

4. Start the API:

```powershell
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` to test the endpoints from the browser.

## API Usage

Both prediction endpoints require an `X-API-Key` header and accept the same JSON body.

Example request:

```powershell
curl.exe -X POST "http://127.0.0.1:8000/predict/forest" `
  -H "Content-Type: application/json" `
  -H "X-API-Key: your-secret-api-key" `
  -d '{\"CreditScore\":600,\"Geography\":\"France\",\"Gender\":\"Male\",\"Age\":40,\"Tenure\":3,\"Balance\":60000,\"NumOfProducts\":2,\"HasCrCard\":1,\"IsActiveMember\":1,\"EstimatedSalary\":50000}'
```

Example response:

```json
{
  "prediction": 0
}
```

The prediction value is `1` for churn and `0` for no churn. Replace `/predict/forest` with `/predict/xgb` to use the XGBoost model.