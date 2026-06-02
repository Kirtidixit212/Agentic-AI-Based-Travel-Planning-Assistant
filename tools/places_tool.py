import json
from pathlib import Path


def discover_places(city, interest="Beach Relaxation", limit=3):
    """
    Recommend tourist places based on destination city and travel interest.

    Args:
        city (str): Destination city.
        interest (str): User travel mood/category.
        limit (int): Number of places to return.

    Returns:
        dict: Recommended places or error message.
    """

    data_path = Path(__file__).resolve().parent.parent / "data" / "places.json"

    try:
        with open(data_path, "r", encoding="utf-8") as file:
            places = json.load(file)

        city_places = [
            place for place in places
            if place["city"].lower() == city.lower()
        ]

        if not city_places:
            return {
                "status": "not_found",
                "message": f"No places found for {city}."
            }

        interest_places = [
            place for place in city_places
            if place["category"].lower() == interest.lower()
        ]

        if not interest_places:
            interest_places = city_places

        recommended_places = sorted(
            interest_places,
            key=lambda x: x["rating"],
            reverse=True
        )[:limit]

        return {
            "status": "success",
            "recommended_places": recommended_places,
            "reason": f"Recommended based on {interest} interest and highest ratings."
        }

    except FileNotFoundError:
        return {
            "status": "error",
            "message": "places.json file not found."
        }

    except json.JSONDecodeError:
        return {
            "status": "error",
            "message": "Invalid JSON format in places.json."
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


if __name__ == "__main__":
    result = discover_places("Goa", "Beach Relaxation", 3)
    print(result)