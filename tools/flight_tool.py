import json
from pathlib import Path


def search_flight(source, destination, preference="Cheapest"):
    """
    Search flights from flights.json based on source, destination, and preference.

    Args:
        source (str): Starting city.
        destination (str): Destination city.
        preference (str): Cheapest, Fastest, or Balanced.

    Returns:
        dict: Selected flight details or error message.
    """

    data_path = Path(__file__).resolve().parent.parent / "data" / "flights.json"

    try:
        with open(data_path, "r", encoding="utf-8") as file:
            flights = json.load(file)

        matched_flights = [
            flight for flight in flights
            if flight["source"].lower() == source.lower()
            and flight["destination"].lower() == destination.lower()
        ]

        if not matched_flights:
            return {
                "status": "not_found",
                "message": f"No flights found from {source} to {destination}."
            }

        if preference.lower() == "cheapest":
            selected_flight = min(matched_flights, key=lambda x: x["price"])

        elif preference.lower() == "fastest":
            selected_flight = min(matched_flights, key=lambda x: x["duration_hours"])

        else:
            selected_flight = sorted(
                matched_flights,
                key=lambda x: (x["price"], x["duration_hours"])
            )[0]

        return {
            "status": "success",
            "selected_flight": selected_flight,
            "reason": f"Selected based on {preference} preference."
        }

    except FileNotFoundError:
        return {
            "status": "error",
            "message": "flights.json file not found."
        }

    except json.JSONDecodeError:
        return {
            "status": "error",
            "message": "Invalid JSON format in flights.json."
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


if __name__ == "__main__":
    result = search_flight("Delhi", "Goa", "Cheapest")
    print(result)