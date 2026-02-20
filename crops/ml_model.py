import joblib
import pandas as pd
import os
from django.conf import settings

MODEL_PATH = os.path.join(settings.BASE_DIR, "rf_model.pkl")
model = joblib.load(MODEL_PATH)

FEATURES = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]

def recommend_crop(N, P, K, temperature, humidity, ph, rainfall):
    X = pd.DataFrame([[
        N, P, K, temperature, humidity, ph, rainfall
    ]], columns=FEATURES)

    probs = model.predict_proba(X)[0]
    crops = model.classes_

    ranked = sorted(zip(crops, probs), key=lambda x: x[1], reverse=True)

    return [
        {"crop": crop, "confidence": round(score * 100, 2)}
        for crop, score in ranked[:3]
    ]
