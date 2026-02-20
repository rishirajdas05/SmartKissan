import requests
from django.conf import settings

def get_weather_and_location(lat, lon):
    weather_url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?lat={lat}&lon={lon}&appid={settings.WEATHER_API_KEY}&units=metric"
    )

    geo_url = (
        f"http://api.openweathermap.org/geo/1.0/reverse"
        f"?lat={lat}&lon={lon}&limit=1&appid={settings.WEATHER_API_KEY}"
    )

    weather = requests.get(weather_url).json()
    geo = requests.get(geo_url).json()

    city = geo[0].get("name", "Unknown")
    state = geo[0].get("state", "")

    return {
        "temperature": weather["main"]["temp"],
        "humidity": weather["main"]["humidity"],
        "rainfall": 200,
        "city": city,
        "state": state
    }
