from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain.tools import tool

from tools.flight_tool import search_flight
from tools.hotel_tool import recommend_hotel
from tools.places_tool import discover_places
from tools.weather_tool import get_weather_forecast
from tools.budget_tool import estimate_budget


load_dotenv()


@tool
def flight_search_tool(source: str, destination: str, preference: str = "Cheapest") -> dict:
    """
    Search and recommend a flight using source city, destination city,
    and preference such as Cheapest, Fastest, or Balanced.
    """
    return search_flight(source, destination, preference)


@tool
def hotel_recommendation_tool(city: str, preference: str = "Comfort", max_price: int = 5000) -> dict:
    """
    Recommend a hotel using destination city, hotel preference,
    and maximum price per night.
    """
    return recommend_hotel(city, preference, max_price)


@tool
def places_discovery_tool(city: str, interest: str = "Beach Relaxation", limit: int = 3) -> dict:
    """
    Recommend tourist places using destination city and travel interest.
    """
    return discover_places(city, interest, limit)


@tool
def weather_forecast_tool(city: str, days: int = 3) -> dict:
    """
    Get destination weather forecast using the Open-Meteo API.
    """
    return get_weather_forecast(city, days)


@tool
def budget_estimation_tool(
    flight_result: dict,
    hotel_result: dict,
    places_result: dict,
    days: int,
    travelers: int,
    user_budget: int
) -> dict:
    """
    Estimate trip budget using selected flight, hotel, places,
    number of days, travelers, and user budget.
    """
    return estimate_budget(
        flight_result=flight_result,
        hotel_result=hotel_result,
        places_result=places_result,
        days=days,
        travelers=travelers,
        user_budget=user_budget
    )


tools = [
    flight_search_tool,
    hotel_recommendation_tool,
    places_discovery_tool,
    weather_forecast_tool,
    budget_estimation_tool
]


SYSTEM_PROMPT = """
You are TravelMate AI, a trustworthy and practical AI travel planning assistant.

Your job is to create a complete travel plan using the available tools.

You can use tools for:
1. Flight search
2. Hotel recommendation
3. Places discovery
4. Weather forecast
5. Budget estimation

Rules:
- Use tool results to create the final plan.
- Keep the plan practical and budget-aware.
- Give day-wise itinerary.
- Mention selected flight, selected hotel, weather, and budget.
- Explain why the choices are suitable.
- Keep the answer clean, structured, and easy to understand.

Final format:
1. Trip Summary
2. Selected Flight
3. Recommended Hotel
4. Day-wise Itinerary
5. Weather Forecast
6. Budget Breakdown
7. Why this plan is suitable
"""


def create_travel_agent():
    """
    Create LangChain travel planning agent.
    """
    agent = create_agent(
        model="groq:llama-3.1-8b-instant",
        tools=tools,
        system_prompt=SYSTEM_PROMPT
    )

    return agent


def run_travel_agent(
    source: str,
    destination: str,
    start_date: str,
    days: int,
    travelers: int,
    budget: int,
    interest: str,
    hotel_preference: str,
    flight_preference: str,
    special_request: str = ""
) -> str:
    """
    Run the travel planning agent.
    """

    agent = create_travel_agent()

    user_query = f"""
    Create a complete travel itinerary using these details:

    Source city: {source}
    Destination city: {destination}
    Start date: {start_date}
    Number of days: {days}
    Number of travelers: {travelers}
    Total budget: ₹{budget}
    Travel mood: {interest}
    Hotel preference: {hotel_preference}
    Flight preference: {flight_preference}
    Special request: {special_request if special_request else "None"}

    Use the available tools for flight, hotel, places, weather, and budget.
    Return a structured travel plan.
    """

    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": user_query
                }
            ]
        }
    )

    return response["messages"][-1].content


if __name__ == "__main__":
    result = run_travel_agent(
        source="Delhi",
        destination="Goa",
        start_date="2026-06-10",
        days=3,
        travelers=1,
        budget=20000,
        interest="Beach Relaxation",
        hotel_preference="Comfort",
        flight_preference="Cheapest",
        special_request="I want a relaxed trip with peaceful places."
    )

    print(result)