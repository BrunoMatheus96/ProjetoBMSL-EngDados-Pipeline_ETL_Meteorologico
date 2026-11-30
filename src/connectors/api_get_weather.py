import requests
from src.config.settings import API_KEY, BASE_URL, REQUEST_TIMEOUT


def get_weather(city: str) -> dict:
    response = requests.get(
        f"{BASE_URL}/weather",
        params={"q": city, "units": "metric", "appid": API_KEY},
        timeout=REQUEST_TIMEOUT,
    )
    response.raise_for_status()
    return response.json()