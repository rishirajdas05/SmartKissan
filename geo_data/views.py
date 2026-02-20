import os
import json
import random
import requests
import joblib
from django.conf import settings
from django.shortcuts import render
from django.http import JsonResponse

# ✅ Load ML Model
MODEL_PATH = os.path.join(settings.BASE_DIR, "css", "ml_model", "crop_model.pkl")
try:
    model = joblib.load(MODEL_PATH)
    print("✅ Model loaded successfully!")
except Exception as e:
    print("⚠️ Model loading failed:", e)
    model = None

# ✅ Load API Key
API_KEY = getattr(settings, "WEATHER_API_KEY", None)


def index_page(request):
    return render(request, "base.html")


def location_fetch_page(request):
    return render(request, "auto_detect.html")


def manual_entry_page(request):
    return render(request, "manual.html")


def store_page(request):
    return render(request, "store.html")


def get_combined_data(request):
    try:
        if model is None:
            return JsonResponse({"error": "Model not found."})

        if "lat" in request.GET:
            lat = request.GET.get("lat")
            lon = request.GET.get("lon")

            # ✅ Get weather data from OpenWeather
            url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
            resp = requests.get(url).json()

            if "main" not in resp:
                return JsonResponse({"error": "Couldn't fetch weather data. Check API key."})

            temperature = resp["main"]["temp"]
            humidity = resp["main"]["humidity"]

            # Random soil data (simulate IoT sensor)
            N, P, K, ph, rainfall = random.randint(10, 100), random.randint(10, 100), random.randint(10, 100), random.randint(5, 8), random.randint(80, 200)
        else:
            body = json.loads(request.body)
            temperature = float(body.get("temperature"))
            humidity = float(body.get("humidity"))
            N = int(body.get("N"))
            P = int(body.get("P"))
            K = int(body.get("K"))
            ph = int(float(body.get("ph")))
            rainfall = int(body.get("rainfall"))

        features = [[N, P, K, temperature, humidity, ph, rainfall]]
        predicted = model.predict(features)[0]

        recommendations = get_top3(predicted)
        return JsonResponse({
            "temperature": temperature,
            "humidity": humidity,
            "N": N,
            "P": P,
            "K": K,
            "ph": ph,
            "recommendations": recommendations
        })
    except Exception as e:
        print("❌ Error in get_combined_data:", e)
        return JsonResponse({"error": str(e)})


def get_top3(predicted_crop):
    base = {
        "rice": ("High humidity", "Nitrogen fertilizer"),
        "wheat": ("Dry climate", "Phosphate fertilizer"),
        "maize": ("Moderate rainfall", "NPK fertilizer"),
        "cotton": ("Warm region", "Potassium fertilizer"),
    }
    all_crops = list(base.keys())
    others = random.sample([c for c in all_crops if c != predicted_crop], 2)
    result = [predicted_crop] + others
    output = []
    for crop in result:
        tips, essentials = base.get(crop, ("General tip", "Basic fertilizer"))
        output.append({
            "crop": crop.capitalize(),
            "tips": tips,
            "essentials": essentials,
            "store_link": "/store/"
        })
    return output
def show_recommendations(request):
    data = {
        "temperature": 23,
        "humidity": 54,
        "ph": 6,
        "N": 93,
        "P": 33,
        "K": 27,
        "recommendations": [
            {"crop": "Cotton", "tips": "Prefers warm, dry climate.", "essentials": "Potassium fertilizer, pest control.", "store_link": "/store/?crop=Cotton"},
            {"crop": "Maize", "tips": "Requires sunlight and medium rainfall.", "essentials": "Balanced NPK fertilizer, compost.", "store_link": "/store/?crop=Maize"},
            {"crop": "Wheat", "tips": "Thrives in cool, dry conditions.", "essentials": "Phosphorus fertilizer, fungicide spray.", "store_link": "/store/?crop=Wheat"},
        ],
    }
    return render(request, "crop_result.html", data)
def crop_result(request):
    data = {
        "temperature": 23,
        "humidity": 60,
        "ph": 6,
        "N": 90,
        "P": 40,
        "K": 55,
        "recommendations": [
            {"crop": "Rice", "tips": "Thrives in high humidity regions.", "store_link": "/store/?crop=Rice"},
            {"crop": "Maize", "tips": "Grows best with moderate rainfall.", "store_link": "/store/?crop=Maize"},
            {"crop": "Cotton", "tips": "Prefers warm, dry climate.", "store_link": "/store/?crop=Cotton"},
        ]
    }
    return render(request, "crop_result.html", data)
