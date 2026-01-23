import streamlit as st
import pandas as pd
from geopy.distance import geodesic

# Page config
st.set_page_config(
    page_title="AI Nearby Places Recommendation",
    layout="wide"
)

# Load data
@st.cache_data
def load_data():
    return pd.read_csv("mumbai_places_data.csv")

df = load_data()

# Header
st.title("🧠 AI-Smart Nearby Places Recommendation System")
st.subheader("Mumbai City")
st.write("Select a category to get Top-5 nearby recommendations")

# User location (fixed for demo – Mumbai)
USER_LOCATION = (19.0760, 72.8777)

# Category selection
category = st.radio(
    "Select Category",
    ["cafe", "hospital", "restaurant"],
    horizontal=True
)

# Recommendation logic
def recommend_places(category):
    data = df[df["category"] == category].copy()

    if data.empty:
        return pd.DataFrame({"Message": ["No data available for this category"]})

    data["distance_km"] = data.apply(
        lambda row: geodesic(
            USER_LOCATION, (row["latitude"], row["longitude"])
        ).km,
        axis=1
    )

    top5 = data.sort_values(
        by=["rating", "distance_km"],
        ascending=[False, True]
    ).head(5)

    return top5[["name", "rating", "distance_km"]]

# Button
if st.button(f"Get {category.capitalize()} Recommendations"):
    result = recommend_places(category)
    st.dataframe(result, use_container_width=True)
