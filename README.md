# Agentic AI-Based Travel Planning Assistant

TravelMate AI is an **Agentic AI-based Travel Planning Assistant** built using **Python, LangChain, Streamlit, Groq LLM API, Open-Meteo API, and JSON datasets**. The project helps users generate personalized travel itineraries by recommending flights, hotels, tourist places, weather forecasts, budget estimation, and an AI-generated travel plan.

---

## Project Overview

Planning a trip usually requires checking multiple platforms for flights, hotels, attractions, weather, and budget. This process can be time-consuming and confusing.

This project solves that problem by creating an AI-powered travel assistant that takes user preferences and generates a structured trip plan in one place. The system uses separate tools for flight search, hotel recommendation, places discovery, weather forecast, and budget estimation. These tools are connected with a LangChain agent, which uses an LLM to generate a complete travel itinerary.

---

## Project Objective

The main objective of this project is to build an intelligent travel planning system that can:

- Understand user travel requirements
- Search suitable flights from JSON data
- Recommend hotels based on city, price, rating, and preference
- Suggest tourist places based on travel mood
- Fetch live weather forecast using Open-Meteo API
- Estimate total trip budget
- Generate a complete AI-based itinerary using LangChain
- Provide both human-readable and structured JSON output

---

## Features

- User-friendly Streamlit interface
- Flight recommendation based on cheapest, fastest, or balanced preference
- Hotel recommendation based on budget, comfort, luxury, or highest rating
- Places recommendation based on travel mood
- Live weather forecast using Open-Meteo API
- Budget estimation including flight, hotel, places, food, and local travel cost
- LangChain agent for AI-generated complete itinerary
- Clean structured JSON output
- Error handling for missing data and API failures
- Scalable architecture for future live API integrations

---

## Tech Stack

- Python
- Streamlit
- LangChain
- Groq API / LLM Integration
- Open-Meteo API
- JSON datasets
- Requests
- Python-dotenv
- Git and GitHub

---

## Project Structure

```text
travel_ai_agent/
│
├── agent/
│   ├── __init__.py
│   └── travel_agent.py
│
├── data/
│   ├── flights.json
│   ├── hotels.json
│   └── places.json
│
├── tools/
│   ├── __init__.py
│   ├── flight_tool.py
│   ├── hotel_tool.py
│   ├── places_tool.py
│   ├── weather_tool.py
│   ├── budget_tool.py
│   └── geocoding_tool.py
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env.example
