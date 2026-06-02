import requests
from tools.geocoding_tool import get_city_coordinates


WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm"
}


def get_weather_forecast(city, days=3):
    """
    Get weather forecast for any city using Open-Meteo Geocoding API
    and Open-Meteo Forecast API.

    Args:
        city (str): Destination city.
        days (int): Number of forecast days.

    Returns:
        dict: Weather forecast details or error message.
    """

    try:
        coordinates = get_city_coordinates(city)

        if coordinates["status"] != "success":
            return coordinates

        latitude = coordinates["latitude"]
        longitude = coordinates["longitude"]
        timezone = coordinates.get("timezone", "auto")

        url = "https://api.open-meteo.com/v1/forecast"

        params = {
            "latitude": latitude,
            "longitude": longitude,
            "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max",
            "timezone": timezone,
            "forecast_days": days
        }

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()
        daily = data.get("daily", {})

        dates = daily.get("time", [])
        weather_codes = daily.get("weather_code", [])
        max_temps = daily.get("temperature_2m_max", [])
        min_temps = daily.get("temperature_2m_min", [])
        precipitation = daily.get("precipitation_sum", [])
        wind_speed = daily.get("wind_speed_10m_max", [])

        forecast = []

        for i in range(min(days, len(dates))):
            code = weather_codes[i]
            condition = WEATHER_CODES.get(code, "Weather condition unavailable")

            forecast.append({
                "date": dates[i],
                "condition": condition,
                "max_temp_celsius": max_temps[i],
                "min_temp_celsius": min_temps[i],
                "precipitation_mm": precipitation[i],
                "max_wind_speed_kmph": wind_speed[i]
            })

        return {
            "status": "success",
            "city": coordinates["name"],
            "country": coordinates["country"],
            "latitude": latitude,
            "longitude": longitude,
            "forecast": forecast,
            "reason": "Weather forecast fetched using Open-Meteo Geocoding and Forecast APIs."
        }

    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "message": f"Weather API error: {e}"
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


if __name__ == "__main__":
    print(get_weather_forecast("Bangalore", 3))