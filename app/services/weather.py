import httpx


def current_weather(latitude: float, longitude: float) -> dict:
    response = httpx.get(
        "https://api.open-meteo.com/v1/forecast",
        params={"latitude": latitude, "longitude": longitude, "current": "temperature_2m"},
        timeout=10,
    )
    response.raise_for_status()
    return response.json()["current"]
