import os, json, joblib, pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

CSV_PATH = "Crop_recommendation.csv"   # put this file in project root
OUT_DIR  = os.path.join("crops", "ml_model")
MODEL_PATH = os.path.join(OUT_DIR, "crop_model.pkl")
ORDER_PATH = os.path.join(OUT_DIR, "feature_order.json")

FEATURE_ORDER = ["N","P","K","temperature","humidity","ph","rainfall"]
TARGET = "label"

def main():
    if not os.path.exists(CSV_PATH):
        raise FileNotFoundError(f"{CSV_PATH} not found in project root.")
    df = pd.read_csv(CSV_PATH)

    for c in FEATURE_ORDER + [TARGET]:
        if c not in df.columns:
            raise ValueError(f"Missing column '{c}'. Columns present: {list(df.columns)}")

    X = df[FEATURE_ORDER]
    y = df[TARGET].astype(str)

    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    clf = RandomForestClassifier(n_estimators=400, random_state=42, n_jobs=-1)
    clf.fit(Xtr, ytr)

    acc = accuracy_score(yte, clf.predict(Xte))
    print(f"Accuracy: {acc:.3f}")

    os.makedirs(OUT_DIR, exist_ok=True)
    joblib.dump(clf, MODEL_PATH)
    with open(ORDER_PATH, "w") as f:
        json.dump(FEATURE_ORDER, f)
    print(f"✅ Saved model to {MODEL_PATH}")
    print(f"✅ Saved feature order to {ORDER_PATH}")

if __name__ == "__main__":
    main()
