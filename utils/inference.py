import pandas as pd
from .CustomerData import CustomerData

def predict_churn(data: CustomerData, model,preprocessor):
    # Convert the Pydantic model to a DataFrame
    df = pd.DataFrame([data.model_dump()])

    # Preprocess the input data
    x_preprocessed = preprocessor.transform(df)

    # Make predictions using the model
    predictions = model.predict(x_preprocessed)

    return {"prediction": int(predictions[0])}