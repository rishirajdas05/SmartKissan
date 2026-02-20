import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

# ✅ Load dataset (or make synthetic data if not available)
try:
    df = pd.read_csv("crop_data.csv")
    print("✅ Loaded existing dataset crop_data.csv")
except FileNotFoundError:
    print("⚠️ No dataset found. Creating synthetic training data...")
    df = pd.DataFrame({
        "N": [90, 85, 60, 75, 70, 40, 55, 65],
        "P": [40, 42, 50, 30, 35, 55, 45, 50],
        "K": [40, 38, 45, 20, 25, 60, 55, 35],
        "temperature": [25, 28, 32, 30, 29, 35, 33, 27],
        "humidity": [80, 75, 60, 65, 70, 50, 55, 85],
        "ph": [6.5, 7.0, 6.8, 7.5, 6.2, 7.8, 6.0, 7.1],
        "rainfall": [200, 180, 100, 120, 130, 90, 110, 210],
        "label": ["rice", "rice", "maize", "wheat", "wheat", "cotton", "barley", "rice"]
    })

# ✅ Split into features & labels
X = df[["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]]
y = df["label"]

# ✅ Train Model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)
print("✅ Model trained successfully!")

# ✅ Save model to correct path
save_dir = os.path.join("crops", "ml_model")
os.makedirs(save_dir, exist_ok=True)
save_path = os.path.join(save_dir, "crop_model.pkl")
joblib.dump(model, save_path)
print(f"💾 Model saved at: {save_path}")
