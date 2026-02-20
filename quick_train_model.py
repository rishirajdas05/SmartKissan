# quick_train_model.py
import os, numpy as np, pandas as pd, joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(42)
N = 600

temp = rng.uniform(15, 35, N)
hum  = rng.uniform(40, 90, N)
ph   = rng.uniform(5.0, 7.8, N)
rain = rng.uniform(50, 300, N)

labels = []
for T, H, PH, R in zip(temp, hum, ph, rain):
    if H > 70 and R > 180 and 24 <= T <= 32: labels.append('rice')
    elif 17 <= T <= 24 and 50 <= H <= 65 and R < 120: labels.append('wheat')
    elif T >= 29 and 55 <= H <= 75 and 100 <= R <= 180: labels.append('maize')
    elif T >= 27 and H >= 65 and R >= 200: labels.append('sugarcane')
    elif 22 <= T <= 28 and 55 <= H <= 75 and 120 <= R <= 200: labels.append('soybean')
    elif 16 <= T <= 22 and 55 <= H <= 70 and 80 <= R <= 160: labels.append('potato')
    else: labels.append(rng.choice(['rice','wheat','maize','sugarcane','soybean','potato']))

df = pd.DataFrame({
    'temperature': temp, 'humidity': hum, 'ph': ph, 'rainfall': rain, 'crop': labels
})
X = df[['temperature', 'humidity', 'ph', 'rainfall']]
y = df['crop']

Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
clf = RandomForestClassifier(n_estimators=300, random_state=42)
clf.fit(Xtr, ytr)

os.makedirs('crops/ml_model', exist_ok=True)
joblib.dump(clf, 'crops/ml_model/crop_model.pkl')
print('✅ Saved model to css/ml_model/crop_model.pkl')
