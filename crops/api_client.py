import os
import requests

OPENWEATHER_WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
OPENWEATHER_REVERSE_URL = "https://api.openweathermap.org/geo/1.0/reverse"


def get_api_key():
    key = os.getenv("OPENWEATHER_API_KEY") or os.getenv("WEATHER_API_KEY")
    if not key:
        raise RuntimeError("OPENWEATHER_API_KEY is missing in environment variables.")
    return key


def fetch_weather(lat: float, lon: float) -> dict:
    key = get_api_key()
    r = requests.get(
        OPENWEATHER_WEATHER_URL,
        params={"lat": lat, "lon": lon, "appid": key, "units": "metric"},
        timeout=12,
    )
    r.raise_for_status()
    data = r.json()

    temp = data.get("main", {}).get("temp")
    humidity = data.get("main", {}).get("humidity")

    # rainfall: OpenWeather gives rain in last 1h/3h (optional)
    rain = 0.0
    if isinstance(data.get("rain"), dict):
        rain = float(data["rain"].get("1h") or data["rain"].get("3h") or 0.0)

    return {"temperature": temp, "humidity": humidity, "rainfall": rain}


def reverse_geocode(lat: float, lon: float) -> dict:
    key = get_api_key()
    r = requests.get(
        OPENWEATHER_REVERSE_URL,
        params={"lat": lat, "lon": lon, "limit": 1, "appid": key},
        timeout=12,
    )
    r.raise_for_status()
    arr = r.json() or []
    if not arr:
        return {"city": "Unknown", "state": "", "country": ""}

    x = arr[0]
    return {
        "city": x.get("name") or "Unknown",
        "state": x.get("state") or "",
        "country": x.get("country") or "",
    }
