import os
import json
import requests
import pandas as pd
import joblib

from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods

_MODEL = None

def _load_model():
    global _MODEL
    if _MODEL is None:
        model_path = settings.BASE_DIR / "rf_model.pkl"
        _MODEL = joblib.load(model_path)
    return _MODEL

def _predict_top_crops(temp, hum, rain, extra=None, top_n=3):
    """
    Supports 3-feature model (temperature, humidity, rainfall)
    and also 7-feature crop dataset model (N,P,K,temp,hum,ph,rainfall)
    """
    model = _load_model()
    n_features = getattr(model, "n_features_in_", 3)

    extra = extra or {}
    if n_features == 3:
        X = pd.DataFrame([{
            "temperature": temp,
            "humidity": hum,
            "rainfall": rain,
        }])
    else:
        # Default/fallback values if your model expects 7 features
        X = pd.DataFrame([{
            "N": float(extra.get("N", 90)),
            "P": float(extra.get("P", 40)),
            "K": float(extra.get("K", 40)),
            "temperature": temp,
            "humidity": hum,
            "ph": float(extra.get("ph", 6.5)),
            "rainfall": rain,
        }])

    proba = model.predict_proba(X)[0]
    classes = list(model.classes_)
    pairs = sorted(zip(classes, proba), key=lambda x: x[1], reverse=True)[:top_n]

    return [{"crop": str(c).title(), "confidence": round(p * 100, 1)} for c, p in pairs]

def _owm_key():
    return os.environ.get("OPENWEATHER_API_KEY", "")

@require_http_methods(["GET"])
def auto_detect_api(request):
    key = _owm_key()
    if not key:
        return JsonResponse({"error": "OPENWEATHER_API_KEY missing in environment/.env"}, status=400)

    lat = request.GET.get("lat")
    lon = request.GET.get("lon")
    if not lat or not lon:
        return JsonResponse({"error": "lat and lon are required"}, status=400)

    try:
        lat_f = float(lat)
        lon_f = float(lon)
    except ValueError:
        return JsonResponse({"error": "lat/lon must be numbers"}, status=400)

    # 1) Reverse geocode -> city/state
    geo_url = "https://api.openweathermap.org/geo/1.0/reverse"
    geo_res = requests.get(geo_url, params={"lat": lat_f, "lon": lon_f, "limit": 1, "appid": key}, timeout=10)
    geo_data = geo_res.json() if geo_res.ok else []
    city = "Unknown"
    state = ""
    country = ""
    if isinstance(geo_data, list) and geo_data:
        city = geo_data[0].get("name", "Unknown")
        state = geo_data[0].get("state", "")
        country = geo_data[0].get("country", "")

    # 2) Weather -> temp/humidity/rain
    w_url = "https://api.openweathermap.org/data/2.5/weather"
    w_res = requests.get(w_url, params={"lat": lat_f, "lon": lon_f, "appid": key, "units": "metric"}, timeout=10)
    if not w_res.ok:
        return JsonResponse({"error": "Failed to fetch weather from OpenWeather"}, status=502)

    w = w_res.json()
    temp = float(w.get("main", {}).get("temp", 0.0))
    hum = float(w.get("main", {}).get("humidity", 0.0))

    rain_obj = w.get("rain", {}) or {}
    # Prefer 1h, else 3h, else 0
    rain = float(rain_obj.get("1h", rain_obj.get("3h", 0.0)))

    # 3) Predict crops
    recs = _predict_top_crops(temp, hum, rain)

    return JsonResponse({
        "location": {"city": city, "state": state, "country": country, "lat": lat_f, "lon": lon_f},
        "weather": {"temperature": temp, "humidity": hum, "rainfall": rain},
        "recommendations": recs,
    })

@require_http_methods(["POST"])
def manual_api(request):
    try:
        payload = json.loads(request.body.decode("utf-8"))
    except Exception:
        payload = request.POST.dict()

    try:
        temp = float(payload.get("temperature"))
        hum = float(payload.get("humidity"))
        rain = float(payload.get("rainfall"))
    except Exception:
        return JsonResponse({"error": "temperature, humidity, rainfall are required and must be numbers"}, status=400)

    extra = {
        "N": payload.get("N"),
        "P": payload.get("P"),
        "K": payload.get("K"),
        "ph": payload.get("ph"),
    }

    recs = _predict_top_crops(temp, hum, rain, extra=extra)
    return JsonResponse({
        "location": {"city": "Manual Input", "state": "", "country": ""},
        "weather": {"temperature": temp, "humidity": hum, "rainfall": rain},
        "recommendations": recs,
    })
