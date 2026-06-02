import json
from pathlib import Path


def recommend_hotel(city, preference="Comfort", max_price=None):
    """
    Recommend a hotel based on city, hotel preference, and optional max price.

    Args:
        city (str): Destination city.
        preference (str): Budget, Comfort, Luxury, or Highest Rated.
        max_price (int, optional): Maximum price per night.

    Returns:
        dict: Selected hotel details or error message.
    """

    data_path = Path(__file__).resolve().parent.parent / "data" / "hotels.json"

    try:
        with open(data_path, "r", encoding="utf-8") as file:
            hotels = json.load(file)

        matched_hotels = [
            hotel for hotel in hotels
            if hotel["city"].lower() == city.lower()
        ]

        if max_price:
            matched_hotels = [
                hotel for hotel in matched_hotels
                if hotel["price_per_night"] <= max_price
            ]

        if not matched_hotels:
            return {
                "status": "not_found",
                "message": f"No hotels found in {city} within the selected budget."
            }

        preference_lower = preference.lower()

        if preference_lower == "budget":
            selected_hotel = min(matched_hotels, key=lambda x: x["price_per_night"])

        elif preference_lower == "luxury":
            luxury_hotels = [
                hotel for hotel in matched_hotels
                if hotel["hotel_type"].lower() == "luxury"
            ]

            if luxury_hotels:
                selected_hotel = max(luxury_hotels, key=lambda x: x["rating"])
            else:
                selected_hotel = max(matched_hotels, key=lambda x: x["rating"])

        elif preference_lower == "highest rated":
            selected_hotel = max(matched_hotels, key=lambda x: x["rating"])

        else:
            comfort_hotels = [
                hotel for hotel in matched_hotels
                if hotel["hotel_type"].lower() == "comfort"
            ]

            if comfort_hotels:
                selected_hotel = max(comfort_hotels, key=lambda x: x["rating"])
            else:
                selected_hotel = max(matched_hotels, key=lambda x: x["rating"])

        return {
            "status": "success",
            "selected_hotel": selected_hotel,
            "reason": f"Selected based on {preference} preference and budget availability."
        }

    except FileNotFoundError:
        return {
            "status": "error",
            "message": "hotels.json file not found."
        }

    except json.JSONDecodeError:
        return {
            "status": "error",
            "message": "Invalid JSON format in hotels.json."
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


if __name__ == "__main__":
    result = recommend_hotel("Goa", "Comfort", 5000)
    print(result)