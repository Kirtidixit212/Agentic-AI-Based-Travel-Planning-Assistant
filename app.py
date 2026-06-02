import streamlit as st
from tools.flight_tool import search_flight
from tools.hotel_tool import recommend_hotel
from tools.places_tool import discover_places
from tools.budget_tool import estimate_budget
from tools.weather_tool import get_weather_forecast
from agent.travel_agent import run_travel_agent

st.set_page_config(
    page_title="TravelMate AI",
    page_icon="🌍",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown(
    """
    <style>
    .stApp {
        background: radial-gradient(circle at top left, #062D2A 0%, #020202 38%, #000000 100%);
        font-family: 'Segoe UI', sans-serif;
        color: #EAFDFC;
    }

    .main-container {
        max-width: 1200px;
        margin: auto;
    }

    .hero {
        padding: 50px 45px;
        border-radius: 30px;
        background: linear-gradient(135deg, rgba(0, 230, 118, 0.12), rgba(102, 217, 255, 0.10));
        border: 1px solid rgba(102, 217, 255, 0.30);
        box-shadow: 0 0 35px rgba(0, 230, 118, 0.12);
        margin-bottom: 28px;
    }

    .hero-small {
        color: #8CFFD9;
        font-size: 16px;
        font-weight: 700;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-bottom: 12px;
    }

    .hero-title {
        color: #66D9FF;
        font-size: 52px;
        font-weight: 900;
        line-height: 1.1;
        margin-bottom: 18px;
        text-shadow: 0 0 18px rgba(102, 217, 255, 0.25);
    }

    .hero-text {
        color: #D6FFFA;
        font-size: 19px;
        line-height: 1.7;
        max-width: 850px;
    }

    .badge-row {
        margin-top: 26px;
    }

    .badge {
        display: inline-block;
        padding: 10px 17px;
        border-radius: 999px;
        margin-right: 8px;
        margin-bottom: 8px;
        background: rgba(7, 24, 28, 0.9);
        color: #8CFFD9;
        border: 1px solid rgba(0, 230, 118, 0.35);
        font-weight: 650;
        box-shadow: 0 0 18px rgba(0, 230, 118, 0.12);
    }

    .section-heading {
        color: #66D9FF;
        font-size: 28px;
        font-weight: 850;
        margin-top: 20px;
        margin-bottom: 6px;
    }

    .section-desc {
        color: #B7FDF5;
        font-size: 15px;
        margin-bottom: 18px;
    }

    .card {
        background: rgba(7, 24, 28, 0.95);
        border: 1px solid rgba(102, 217, 255, 0.24);
        border-radius: 24px;
        padding: 24px;
        box-shadow: 0 0 26px rgba(102, 217, 255, 0.08);
        margin-bottom: 22px;
    }

    .mini-card {
        background: rgba(7, 24, 28, 0.96);
        border: 1px solid rgba(0, 230, 118, 0.24);
        border-radius: 22px;
        padding: 20px;
        text-align: center;
        min-height: 150px;
        box-shadow: 0 0 22px rgba(0, 230, 118, 0.08);
    }

    .mini-icon {
        font-size: 34px;
        margin-bottom: 8px;
    }

    .mini-title {
        color: #8CFFD9;
        font-size: 18px;
        font-weight: 800;
        margin-bottom: 6px;
    }

    .mini-text {
        color: #C9FFF8;
        font-size: 14px;
        line-height: 1.5;
    }

    .output-card {
        background: linear-gradient(135deg, rgba(7, 24, 28, 0.98), rgba(3, 35, 39, 0.96));
        border: 1px solid rgba(0, 230, 118, 0.35);
        border-left: 7px solid #00E676;
        border-radius: 24px;
        padding: 28px;
        box-shadow: 0 0 30px rgba(0, 230, 118, 0.12);
        margin-top: 24px;
    }

    .output-title {
        color: #66D9FF;
        font-size: 25px;
        font-weight: 850;
        margin-bottom: 16px;
    }

    .output-line {
        color: #EAFDFC;
        font-size: 16px;
        margin-bottom: 8px;
    }

    .highlight {
        color: #8CFFD9;
        font-weight: 800;
    }

    div.stButton > button {
        background: linear-gradient(135deg, #00E676, #66D9FF);
        color: #001B1A;
        border: none;
        border-radius: 16px;
        padding: 15px 28px;
        font-size: 18px;
        font-weight: 850;
        width: 100%;
        box-shadow: 0 0 22px rgba(0, 230, 118, 0.32);
        transition: all 0.3s ease;
    }

    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 0 30px rgba(102, 217, 255, 0.45);
        color: #001B1A;
    }

    label {
        color: #B7FDF5 !important;
        font-weight: 700 !important;
    }

    .stTextInput input,
    .stNumberInput input,
    .stDateInput input,
    .stTextArea textarea {
        background-color: #07181C !important;
        color: #EAFDFC !important;
        border: 1px solid rgba(102, 217, 255, 0.35) !important;
        border-radius: 12px !important;
    }

    .stSelectbox div[data-baseweb="select"] > div {
        background-color: #07181C !important;
        color: #EAFDFC !important;
        border: 1px solid rgba(102, 217, 255, 0.35) !important;
        border-radius: 12px !important;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #020202, #062D2A);
        border-right: 1px solid rgba(102, 217, 255, 0.25);
    }

    [data-testid="stSidebar"] * {
        color: #EAFDFC;
    }

    .footer {
        text-align: center;
        color: #B7FDF5;
        padding: 25px;
        font-size: 14px;
    }

    h1, h2, h3, p, div, span {
        font-family: 'Segoe UI', sans-serif;
    }
    /* ---------------- HOVER EFFECTS ---------------- */

.hero {
    transition: transform 0.35s ease, box-shadow 0.35s ease, border 0.35s ease;
}

.hero:hover {
    transform: translateY(-6px) scale(1.01);
    box-shadow: 0 0 45px rgba(102, 217, 255, 0.22);
    border: 1px solid rgba(0, 230, 118, 0.45);
}

.badge {
    transition: transform 0.25s ease, box-shadow 0.25s ease, background 0.25s ease;
}

.badge:hover {
    transform: translateY(-4px) scale(1.05);
    background: rgba(0, 230, 118, 0.18);
    box-shadow: 0 0 24px rgba(0, 230, 118, 0.28);
}

.mini-card {
    transition: transform 0.35s ease, box-shadow 0.35s ease, border 0.35s ease;
    cursor: pointer;
}

.mini-card:hover {
    transform: translateY(-10px) scale(1.04);
    box-shadow: 0 0 35px rgba(102, 217, 255, 0.28);
    border: 1px solid rgba(102, 217, 255, 0.55);
}

.card {
    transition: transform 0.35s ease, box-shadow 0.35s ease, border 0.35s ease;
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: 0 0 34px rgba(0, 230, 118, 0.18);
    border: 1px solid rgba(0, 230, 118, 0.38);
}

.output-card {
    transition: transform 0.35s ease, box-shadow 0.35s ease;
}

.output-card:hover {
    transform: translateY(-6px) scale(1.01);
    box-shadow: 0 0 38px rgba(0, 230, 118, 0.25);
}

div.stButton > button {
    transition: transform 0.3s ease, box-shadow 0.3s ease, letter-spacing 0.3s ease;
}

div.stButton > button:hover {
    transform: translateY(-4px) scale(1.03);
    box-shadow: 0 0 35px rgba(102, 217, 255, 0.55);
    letter-spacing: 0.5px;
}

.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stTextArea textarea {
    transition: border 0.25s ease, box-shadow 0.25s ease, transform 0.25s ease;
}

.stTextInput input:hover,
.stNumberInput input:hover,
.stDateInput input:hover,
.stTextArea textarea:hover {
    border: 1px solid rgba(0, 230, 118, 0.65) !important;
    box-shadow: 0 0 16px rgba(0, 230, 118, 0.22);
    transform: scale(1.01);
}

.stSelectbox div[data-baseweb="select"] > div {
    transition: border 0.25s ease, box-shadow 0.25s ease, transform 0.25s ease;
}

.stSelectbox div[data-baseweb="select"] > div:hover {
    border: 1px solid rgba(0, 230, 118, 0.65) !important;
    box-shadow: 0 0 16px rgba(0, 230, 118, 0.22);
    transform: scale(1.01);
}
/* Hide Streamlit input instruction text like "Press Enter to submit form" */
[data-testid="InputInstructions"] {
    display: none !important;
    visibility: hidden !important;
    height: 0px !important;
}
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("## 🌍 TravelMate AI")
    st.write("Your intelligent travel planning companion.")
    st.markdown("---")
    st.markdown("### What it plans")
    st.write("✈️ Flights")
    st.write("🏨 Hotels")
    st.write("📍 Places")
    st.write("🌦️ Weather")
    st.write("💸 Budget")
    st.markdown("---")
    st.info("Enter your trip details and generate a structured travel plan.")

# ---------------- MAIN UI ----------------
st.markdown('<div class="main-container">', unsafe_allow_html=True)

# HERO
st.markdown(
    """
    <div class="hero">
        <div class="hero-small">Agentic AI Travel Planner</div>
        <div class="hero-title">Plan Trips With Freedom, Joy & Trust</div>
        <div class="hero-text">
            TravelMate AI helps you create personalized itineraries using flights, hotels, places,
            weather, budget estimation, and AI-powered decision making. Designed for travelers who
            want a simple, happy, and reliable planning experience.
        </div>
        <div class="badge-row">
            <span class="badge">✅ Personalized</span>
            <span class="badge">💰 Budget Aware</span>
            <span class="badge">🌦️ Weather Smart</span>
            <span class="badge">🧠 LangChain Powered</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# FEATURE CARDS
st.markdown('<div class="section-heading">Why travelers can trust this planner</div>', unsafe_allow_html=True)
st.markdown('<div class="section-desc">A clean AI workflow that combines data, tools, and practical recommendations.</div>', unsafe_allow_html=True)

f1, f2, f3, f4 = st.columns(4)

with f1:
    st.markdown(
        """
        <div class="mini-card">
            <div class="mini-icon">🕊️</div>
            <div class="mini-title">Freedom</div>
            <div class="mini-text">Choose your budget, travel mood, and comfort level.</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with f2:
    st.markdown(
        """
        <div class="mini-card">
            <div class="mini-icon">😊</div>
            <div class="mini-title">Happiness</div>
            <div class="mini-text">Avoid confusion and get one clear trip plan.</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with f3:
    st.markdown(
        """
        <div class="mini-card">
            <div class="mini-icon">🛡️</div>
            <div class="mini-title">Trust</div>
            <div class="mini-text">Recommendations include reasoning and budget logic.</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with f4:
    st.markdown(
        """
        <div class="mini-card">
            <div class="mini-icon">🧭</div>
            <div class="mini-title">Guidance</div>
            <div class="mini-text">Day-wise itinerary with weather and places.</div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("<br>", unsafe_allow_html=True)

# FORM SECTION
st.markdown('<div class="section-heading">Create your travel plan</div>', unsafe_allow_html=True)
st.markdown('<div class="section-desc">Fill your trip details below. The agent will later use tools to select flights, hotels, places, weather, and budget.</div>', unsafe_allow_html=True)

with st.form("travel_form"):
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("### 1️⃣ Basic Trip Details")

    col1, col2 = st.columns(2)

    with col1:
        source = st.text_input(
            "Departure City",
            placeholder="Type your starting city, e.g. Delhi",
            key="departure_city_input",
            value=""
        )

    start_date = st.date_input("Start Date")

    days = st.number_input(
        "Number of Days",
        min_value=1,
        max_value=7,
        value=3
    )

    with col2:
        destination = st.text_input(
            "Destination City",
            placeholder="Type your destination city, e.g. Goa",
            key="destination_city_input",
            value=""
        )

        budget = st.number_input(
            "Total Budget in ₹",
            min_value=1000,
            value=20000,
            step=1000
        )

        travelers = st.number_input(
            "Number of Travelers",
            min_value=1,
            max_value=10,
            value=1
        )

    st.markdown("---")
    st.markdown("### 2️⃣ Travel Preferences")

    p1, p2, p3 = st.columns(3)

    with p1:
        interest = st.selectbox(
            "Travel Mood",
            [
                "Beach Relaxation",
                "Adventure",
                "Heritage & Culture",
                "Nature Escape",
                "Shopping",
                "Food Exploration",
                "Family Friendly",
                "Budget Travel"
            ]
        )

    with p2:
        hotel_preference = st.selectbox(
            "Hotel Preference",
            ["Budget", "Comfort", "Luxury", "Highest Rated"]
        )

    with p3:
        flight_preference = st.selectbox(
            "Flight Preference",
            ["Cheapest", "Fastest", "Balanced"]
        )

    special_request = st.text_area(
        "Special Request",
        placeholder="Example: I want peaceful places, less crowd, and a relaxed schedule."
    )

    submitted = st.form_submit_button("✨ Generate My Travel Plan")

    st.markdown('</div>', unsafe_allow_html=True)

# OUTPUT
if submitted:
    source = source.strip().title()
    destination = destination.strip().title()

    if not source or not destination:
        st.warning("Please enter both departure and destination cities.")

    elif source == destination:
        st.warning("Departure city and destination city should be different.")

    else:
        # ---------------- TOOL CALLS ----------------
        flight_result = search_flight(
            source=source,
            destination=destination,
            preference=flight_preference
        )

        hotel_budget = budget // days

        hotel_result = recommend_hotel(
            city=destination,
            preference=hotel_preference,
            max_price=hotel_budget
        )

        places_result = discover_places(
            city=destination,
            interest=interest,
            limit=days
        )

        budget_result = estimate_budget(
            flight_result=flight_result,
            hotel_result=hotel_result,
            places_result=places_result,
            days=days,
            travelers=travelers,
            user_budget=budget
        )

        weather_result = get_weather_forecast(
            city=destination,
            days=days
        )

        # ---------------- LANGCHAIN / AI ITINERARY ----------------
        try:
            with st.spinner("🤖 TravelMate AI is creating your complete itinerary..."):
                ai_itinerary = run_travel_agent(
                    source=source,
                    destination=destination,
                    start_date=str(start_date),
                    days=days,
                    travelers=travelers,
                    budget=budget,
                    interest=interest,
                    hotel_preference=hotel_preference,
                    flight_preference=flight_preference,
                    special_request=special_request
                )

        except Exception as e:
            ai_itinerary = None
            ai_error = str(e)

        else:
            ai_error = None

        # ---------------- TRIP SUMMARY ----------------
        st.markdown("## 🌈 Travel Plan Request Summary")

        with st.container(border=True):
            col1, col2 = st.columns(2)

            with col1:
                st.write(f"**Trip:** {source} → {destination}")
                st.write(f"**Start Date:** {start_date}")
                st.write(f"**Duration:** {days} days")
                st.write(f"**Travelers:** {travelers}")

            with col2:
                st.write(f"**Budget:** ₹{budget}")
                st.write(f"**Travel Mood:** {interest}")
                st.write(f"**Hotel Preference:** {hotel_preference}")
                st.write(f"**Flight Preference:** {flight_preference}")

            st.write(
                f"**Special Request:** {special_request if special_request else 'No special request added.'}"
            )

        # ---------------- FLIGHT RECOMMENDATION ----------------
        st.markdown("## ✈️ Flight Recommendation")

        with st.container(border=True):
            if flight_result["status"] == "success":
                flight = flight_result["selected_flight"]

                col1, col2 = st.columns(2)

                with col1:
                    st.write(f"**Selected Flight:** {flight['airline']} ({flight['flight_id']})")
                    st.write(f"**Route:** {flight['source']} → {flight['destination']}")
                    st.write(f"**Departure:** {flight['departure_time']}")
                    st.write(f"**Arrival:** {flight['arrival_time']}")

                with col2:
                    st.write(f"**Duration:** {flight['duration_hours']} hours")
                    st.write(f"**Price:** ₹{flight['price']}")
                    st.write(f"**Reason:** {flight_result['reason']}")
            else:
                st.info(
                    "Live flight data is not connected for this route yet. "
                    "This demo currently uses sample flight JSON data."
                )
                if "message" in flight_result:
                    st.caption(flight_result["message"])

        # ---------------- HOTEL RECOMMENDATION ----------------
        st.markdown("## 🏨 Hotel Recommendation")

        with st.container(border=True):
            if hotel_result["status"] == "success":
                hotel = hotel_result["selected_hotel"]
                amenities = ", ".join(hotel["amenities"])

                col1, col2 = st.columns(2)

                with col1:
                    st.write(f"**Selected Hotel:** {hotel['name']} ({hotel['hotel_id']})")
                    st.write(f"**City:** {hotel['city']}")
                    st.write(f"**Type:** {hotel['hotel_type']}")
                    st.write(f"**Price/Night:** ₹{hotel['price_per_night']}")

                with col2:
                    st.write(f"**Rating:** {hotel['rating']} ⭐")
                    st.write(f"**Amenities:** {amenities}")
                    st.write(f"**Reason:** {hotel_result['reason']}")
            else:
                st.info(
                    "Live hotel data is not connected for this city yet. "
                    "This demo currently uses sample hotel JSON data."
                )
                if "message" in hotel_result:
                    st.caption(hotel_result["message"])

        # ---------------- PLACES RECOMMENDATION ----------------
        st.markdown("## 📍 Places Recommendation")

        with st.container(border=True):
            if places_result["status"] == "success":
                st.write(f"**Reason:** {places_result['reason']}")

                recommended_places = places_result["recommended_places"]

                for index, place in enumerate(recommended_places, start=1):
                    st.markdown(f"### Day {index}: {place['name']}")

                    col1, col2 = st.columns(2)

                    with col1:
                        st.write(f"**Category:** {place['category']}")
                        st.write(f"**Rating:** {place['rating']} ⭐")
                        st.write(f"**Best Time:** {place['best_time']}")

                    with col2:
                        st.write(f"**Estimated Cost:** ₹{place['estimated_cost']}")
                        st.write(f"**Description:** {place['description']}")

                    st.markdown("---")
            else:
                st.info(
                    "Live places API is not connected for this city yet. "
                    "This demo currently uses sample places JSON data."
                )
                if "message" in places_result:
                    st.caption(places_result["message"])

        # ---------------- WEATHER FORECAST ----------------
        st.markdown("## 🌦️ Weather Forecast")

        with st.container(border=True):
            if weather_result["status"] == "success":
                st.write(f"**Reason:** {weather_result['reason']}")

                for index, day_weather in enumerate(weather_result["forecast"], start=1):
                    st.markdown(f"### Day {index}: {day_weather['date']}")

                    max_temp = day_weather.get("max_temp_celsius", day_weather.get("max_temp", "N/A"))
                    min_temp = day_weather.get("min_temp_celsius", day_weather.get("min_temp", "N/A"))
                    precipitation = day_weather.get("precipitation_mm", day_weather.get("precipitation", "N/A"))
                    wind_speed = day_weather.get("max_wind_speed_kmph", day_weather.get("wind_speed", "N/A"))

                    col1, col2 = st.columns(2)

                    with col1:
                        st.write(f"**Condition:** {day_weather['condition']}")
                        st.write(f"**Max Temperature:** {max_temp}°C")
                        st.write(f"**Min Temperature:** {min_temp}°C")

                    with col2:
                        st.write(f"**Precipitation:** {precipitation} mm")
                        st.write(f"**Max Wind Speed:** {wind_speed} km/h")

                    st.markdown("---")
            else:
                st.warning(weather_result["message"])

        # ---------------- BUDGET ESTIMATION ----------------
        st.markdown("## 💸 Budget Estimation")

        with st.container(border=True):
            if budget_result["status"] != "error":
                col1, col2 = st.columns(2)

                with col1:
                    st.write(f"**Flight Cost:** ₹{budget_result['flight_cost']}")
                    st.write(f"**Hotel Cost:** ₹{budget_result['hotel_cost']}")
                    st.write(f"**Places/Activities Cost:** ₹{budget_result['places_cost']}")

                with col2:
                    st.write(f"**Food Cost:** ₹{budget_result['food_cost']}")
                    st.write(f"**Local Travel Cost:** ₹{budget_result['local_travel_cost']}")
                    st.write(f"**User Budget:** ₹{budget_result['user_budget']}")

                st.markdown("---")
                st.write(f"### Total Estimated Cost: ₹{budget_result['total_cost']}")

                if budget_result["status"] == "within_budget":
                    st.success(budget_result["message"])
                else:
                    st.error(budget_result["message"])
            else:
                st.warning(budget_result["message"])

        # ---------------- AI GENERATED ITINERARY ----------------
        st.markdown("## 🤖 AI-Generated Complete Itinerary")

        with st.container(border=True):
            if ai_itinerary:
                st.markdown(ai_itinerary)
            else:
                st.warning("AI itinerary could not be generated right now.")
                st.write("Your rule-based recommendations above are still available.")
                st.caption(f"Technical error: {ai_error}")

        # ---------------- STRUCTURED JSON OUTPUT ----------------
        st.markdown("## 🧾 Structured JSON Output")

        structured_output = {
            "trip_summary": {
                "source": source,
                "destination": destination,
                "start_date": str(start_date),
                "duration_days": days,
                "travelers": travelers,
                "user_budget": budget,
                "travel_mood": interest,
                "hotel_preference": hotel_preference,
                "flight_preference": flight_preference,
                "special_request": special_request if special_request else "No special request added."
            },
            "flight_recommendation": flight_result,
            "hotel_recommendation": hotel_result,
            "places_recommendation": places_result,
            "weather_forecast": weather_result,
            "budget_estimation": budget_result,
            "ai_generated_itinerary": ai_itinerary if ai_itinerary else "AI itinerary not available"
        }

        with st.expander("View Clean JSON Output"):
            st.json(structured_output)

# FOOTER
st.markdown(
    """
    <div class="footer">
        Built for travelers who want freedom, happiness, and trustworthy AI planning.
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown('</div>', unsafe_allow_html=True)
