from pathlib import Path
import joblib

def load_baseline(model_path: str | Path):
    return joblib.load(model_path)

def predict_intent(model, text: str) -> str:
    return str(model.predict([text])[0])
