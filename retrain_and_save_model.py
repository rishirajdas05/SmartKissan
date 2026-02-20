import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle, os

# Simple built-in dataset
data = {
    "N": [90, 40, 60, 20, 80, 70],
    "P": [42, 35, 50, 15, 38, 55],
    "K": [43, 30, 50, 20, 40, 45],
    "temperature": [22, 26, 24, 30, 28, 20],
    "humidity": [80, 65, 70, 60, 75, 82],
    "ph": [6.5, 6.8, 6.4, 5.8, 7.0, 6.9],
    "rainfall": [200, 150, 180, 250, 170, 210],
    "crop": ["rice", "maize", "wheat", "sugarcane", "cotton", "barley"],
}

df = pd.DataFrame(data)
X = df[["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]]
y = df["crop"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

os.makedirs("crops/ml_model", exist_ok=True)
with open("crops/ml_model/crop_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained and saved successfully!")
