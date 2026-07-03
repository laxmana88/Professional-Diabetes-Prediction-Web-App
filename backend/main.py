from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import joblib
import os
import pandas as pd

app = FastAPI(title="Diabetes Prediction API")

# Load model
model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
model = None

@app.on_event("startup")
def load_model():
    global model
    if os.path.exists(model_path):
        model = joblib.load(model_path)
        print("Model loaded successfully.")
    else:
        print(f"Warning: Model not found at {model_path}. Please run train_model.py first.")

class PatientData(BaseModel):
    preg: float
    plas: float
    pres: float
    skin: float
    insu: float
    mass: float
    pedi: float
    age: float

@app.post("/predict")
def predict(data: PatientData):
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded.")
    
    # Create DataFrame for prediction
    input_data = pd.DataFrame([{
        'preg': data.preg,
        'plas': data.plas,
        'pres': data.pres,
        'skin': data.skin,
        'insu': data.insu,
        'mass': data.mass,
        'pedi': data.pedi,
        'age': data.age
    }])
    
    # Predict
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0].tolist()
    
    return {
        "prediction": int(prediction),
        "probability": probability,
        "message": "High Risk of Diabetes" if prediction == 1 else "Low Risk of Diabetes"
    }

# Mount the frontend directory to serve static files
frontend_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'frontend')
app.mount("/", StaticFiles(directory=frontend_path, html=True), name="frontend")
