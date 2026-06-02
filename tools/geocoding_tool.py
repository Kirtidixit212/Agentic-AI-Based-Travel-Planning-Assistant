import requests


def get_city_coordinates(city):
    """
    Get latitude and longitude for any city using Open-Meteo Geocoding API.

    Args:
        city (str): City name entered by user.

    Returns:
        dict: Latitude, longitude, city name, country, or error message.
    """

    try:
        url = "https://geocoding-api.open-meteo.com/v1/search"

        params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        if "results" not in data or not data["results"]:
            return {
                "status": "not_found",
                "message": f"Coordinates not found for {city}."
            }

        result = data["results"][0]

        return {
            "status": "success",
            "name": result.get("name"),
            "country": result.get("country"),
            "latitude": result.get("latitude"),
            "longitude": result.get("longitude"),
            "timezone": result.get("timezone", "auto")
        }

    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "message": f"Geocoding API error: {e}"
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


if __name__ == "__main__":
    print(get_city_coordinates("Bangalore"))