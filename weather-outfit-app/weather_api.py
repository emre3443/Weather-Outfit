import os
import requests
from dotenv import load_dotenv

load_dotenv()  # .env dosyasını yükle


OPENWEATHER_URL = "https://api.openweathermap.org/data/2.5/"
API_KEY = os.getenv("OPENWEATHER_API_KEY")


def get_current_weather(city):
    url = OPENWEATHER_URL + "weather"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "tr"
    }
    res = requests.get(url, params=params)
    return res.json() if res.status_code == 200 else None


def get_forecast(city):
    url = OPENWEATHER_URL + "forecast"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "tr"
    }
    res = requests.get(url, params=params)
    return res.json() if res.status_code == 200 else None


def get_uv_index(lat, lon):
    url = OPENWEATHER_URL + "uvi"
    params = {
        "appid": API_KEY,
        "lat": lat,
        "lon": lon
    }
    res = requests.get(url, params=params)
    return res.json() if res.status_code == 200 else None


def get_location_by_ip(ip=""):
    url = f"https://ipinfo.io/{ip}/json"
    res = requests.get(url)
    if res.status_code == 200:
        data = res.json()
        return data.get("city")
    return None