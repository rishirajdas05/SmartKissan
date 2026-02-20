# build_large_dataset_and_train.py
import os, numpy as np, pandas as pd, joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, top_k_accuracy_score

N = 100_000                # size of synthetic dataset
rng = np.random.default_rng(123)

def label_for(t, h, pH, r):
    """Rule-based scoring -> pick the best matching crop; ties broken randomly."""
    scores = [
        ("rice",      int(h > 75) + int(r > 180) + int(24 <= t <= 34) + int(5.5 <= pH <= 7.2)),
        ("wheat",     int(18 <= t <= 25) + int(h < 65) + int(r < 120) + int(6.0 <= pH <= 7.5)),
        ("maize",     int(27 <= t <= 33) + int(55 <= h <= 75) + int(100 <= r <= 180) + int(5.8 <= pH <= 7.2)),
        ("sugarcane", int(25 <= t <= 35) + int(h >= 65) + int(r >= 200) + int(5.5 <= pH <= 7.5)),
        ("soybean",   int(22 <= t <= 28) + int(55 <= h <= 75) + int(120 <= r <= 200) + int(6.0 <= pH <= 7.4)),
        ("potato",    int(15 <= t <= 22) + int(55 <= h <= 70) + int(80 <= r <= 160)  + int(5.2 <= pH <= 6.5)),
    ]
    best = max(s for _, s in scores)
    candidates = [c for c, s in scores if s == best]
    return rng.choice(candidates)

# Generate realistic ranges
temp  = rng.uniform(15, 35, N)   # °C
hum   = rng.uniform(40, 95, N)   # %
pH    = rng.uniform(5.0, 7.8, N) # soil pH
rain  = rng.uniform(50, 300, N)  # mm

labels = [label_for(t, h, p, r) for t, h, p, r in zip(temp, hum, pH, rain)]

df = pd.DataFrame({
    "temperature": temp,
    "humidity": hum,
    "ph": pH,
    "rainfall": rain,
    "crop": labels,
})
df.to_csv("crop_data_large.csv", index=False)
print("✅ Wrote dataset:", "crop_data_large.csv", "| rows:", len(df))

# Train model
X = df[["temperature", "humidity", "ph", "rainfall"]]
y = df["crop"]
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

clf = RandomForestClassifier(n_estimators=400, random_state=42, n_jobs=-1)
clf.fit(Xtr, ytr)

# Metrics
yhat = clf.predict(Xte)
acc = accuracy_score(yte, yhat)
top3 = top_k_accuracy_score(yte, clf.predict_proba(Xte), k=3, labels=clf.classes_)
print(f"Accuracy: {acc:.3f} | Top-3: {top3:.3f}")
print("Class mix:\n", y.value_counts(normalize=True).round(3))

# Save model
os.makedirs("crops/ml_model", exist_ok=True)
out_path = "crops/ml_model/crop_model.pkl"
joblib.dump(clf, out_path)
print("✅ Saved model to:", out_path)
