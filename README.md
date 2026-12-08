# Customer Churn Prediction - Machine Learning Project

A supervised machine learning project that predicts whether a bank customer is likely to leave the bank. The project compares a Random Forest classifier with an XGBoost classifier and serves both trained models through a FastAPI application.

## Models

- Random Forest
- XGBoost
- Preprocessing pipeline for handling and transforming customer features

The API accepts customer details, preprocesses the input, and returns a binary prediction:

- `0` = Customer is likely to remain
- `1` = Customer is likely to churn

## Dataset

The project uses `data/churn-data.csv`, which contains customer information such as credit score, geography, gender, age, tenure, account balance, number of products, credit card status, membership status, and estimated salary.

The model training, evaluation, and comparison steps are available in `notebooks/notebook.ipynb`.

## Project Structure

```text
.
├── data/
│   └── churn-data.csv
├── models/
│   ├── preprocessor.pkl
│   ├── forest_tuned.pkl
│   └── xgb-tuned.pkl
├── notebooks/
│   └── notebook.ipynb
├── utils/
│   ├── config.py
│   ├── CustomerData.py
│   └── inference.py
├── main.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.9 or newer
- pip

## Installation

1. Clone the repository:

```powershell
git clone https://github.com/mhamedhassan-hub/Machine-Learning-Churn-Prediction.git
cd Machine-Learning-Churn-Prediction
```

2. Create a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

4. Create a `.env` file in the project root:

```env
APP_NAME=Churn-Detection
VERSION=1.0
SECRET_KEY_TOKEN=replace-with-a-secure-api-key
```

## Run the API

```powershell
uvicorn main:app --reload
```

Open the interactive Swagger documentation at:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Model | Authentication |
|---|---|---|---|
| `GET` | `/` | Health check | None |
| `POST` | `/predict/forest` | Random Forest | `X-API-Key` |
| `POST` | `/predict/xgb` | XGBoost | `X-API-Key` |

## Example Request

```powershell
curl.exe -X POST "http://127.0.0.1:8000/predict/forest" `
  -H "Content-Type: application/json" `
  -H "X-API-Key: replace-with-a-secure-api-key" `
  -d '{\"CreditScore\":600,\"Geography\":\"France\",\"Gender\":\"Male\",\"Age\":40,\"Tenure\":3,\"Balance\":60000,\"NumOfProducts\":2,\"HasCrCard\":1,\"IsActiveMember\":1,\"EstimatedSalary\":50000}'
```

Example response:

```json
{
  "prediction": 0
}
```

Use `/predict/xgb` instead of `/predict/forest` to generate a prediction with the XGBoost model.

## Security

Prediction endpoints require the `X-API-Key` header. Store the real key in `.env` and keep `.env` out of version control. Never commit API keys or passwords.
