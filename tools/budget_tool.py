def estimate_budget(
    flight_result,
    hotel_result,
    places_result,
    days,
    travelers,
    user_budget,
    food_per_day=800,
    local_travel_per_day=500
):
    """
    Estimate total trip budget using flight, hotel, places, food, and local travel cost.

    Args:
        flight_result (dict): Output from flight tool.
        hotel_result (dict): Output from hotel tool.
        places_result (dict): Output from places tool.
        days (int): Number of travel days.
        travelers (int): Number of travelers.
        user_budget (int): User's entered budget.
        food_per_day (int): Estimated food cost per person per day.
        local_travel_per_day (int): Estimated local travel cost per person per day.

    Returns:
        dict: Budget breakdown and affordability status.
    """

    try:
        flight_cost = 0
        hotel_cost = 0
        places_cost = 0

        if flight_result["status"] == "success":
            flight_cost = flight_result["selected_flight"]["price"] * travelers

        if hotel_result["status"] == "success":
            hotel_price = hotel_result["selected_hotel"]["price_per_night"]
            hotel_cost = hotel_price * days

        if places_result["status"] == "success":
            places_cost = sum(
                place["estimated_cost"]
                for place in places_result["recommended_places"]
            ) * travelers

        food_cost = food_per_day * days * travelers
        local_travel_cost = local_travel_per_day * days * travelers

        total_cost = (
            flight_cost
            + hotel_cost
            + places_cost
            + food_cost
            + local_travel_cost
        )

        remaining_budget = user_budget - total_cost

        if remaining_budget >= 0:
            status = "within_budget"
            message = f"Your trip is within budget. Estimated savings: ₹{remaining_budget}."
        else:
            status = "over_budget"
            message = f"Your trip is over budget by ₹{abs(remaining_budget)}."

        return {
            "status": status,
            "flight_cost": flight_cost,
            "hotel_cost": hotel_cost,
            "places_cost": places_cost,
            "food_cost": food_cost,
            "local_travel_cost": local_travel_cost,
            "total_cost": total_cost,
            "user_budget": user_budget,
            "remaining_budget": remaining_budget,
            "message": message
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


if __name__ == "__main__":
    print("Budget tool ready.")