from fastapi import FastAPI , HTTPException, Depends
from fastapi.security import APIKeyHeader
from fastapi.middleware.cors import CORSMiddleware


from utils.config import forest_model, xgboost_model, preprocessor, APP_NAME, SECRET_KEY_TOKEN, VERSION
from utils.CustomerData import CustomerData
from utils.inference import predict_churn

# creat api & cross orgin resourse  

app = FastAPI(title=APP_NAME, version=VERSION)
app.add_middleware(
   CORSMiddleware,
   allow_origins=["*"],
   allow_methods=["*"],
   allow_headers=["*"],
)




@app.get("/")
async def read_root():
    return {"message": "churn prediction model is running!"}

# for API KEY SECURITY 
api_key_header = APIKeyHeader(name='X-API-Key')
async def verify_api_key(api_key: str=Depends(api_key_header)):
    if api_key != SECRET_KEY_TOKEN:
        raise HTTPException(status_code=403, detail="You are not authorized to use this API")
    return api_key



@app.post('/predict/forest', tags=['Models'])
async def predict_forest(data: CustomerData, api_key: str=Depends(verify_api_key)) -> dict:

    try:
        result = predict_churn(data=data, preprocessor=preprocessor, model=forest_model)
        return result
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post('/predict/xgb', tags=['Models'])
async def predict_xgb(data: CustomerData, api_key: str=Depends(verify_api_key)) -> dict:

    try:
        result = predict_churn(data=data, preprocessor=preprocessor, model=xgboost_model)
        return result
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    