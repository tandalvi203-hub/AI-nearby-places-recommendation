import streamlit as st
import pandas as pd
from geopy.distance import geodesic
import pydeck as pdk

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="AI-Smart Nearby Places Recommendation System",
    layout="wide"
)

# -------------------------------
# Load Data
# -------------------------------
@st.cache_data
def load_data():
    return pd.read_csv("Dataset_Mumbai.csv")

df = load_data()

# -------------------------------
# User Location (Mumbai)
# -------------------------------
USER_LOCATION = (19.0760, 72.8777)

# -------------------------------
# Recommendation Logic
# -------------------------------
def recommend_places(category):
    data = df[df["category"] == category].copy()

    if data.empty:
        return pd.DataFrame()

    data["distance_km"] = data.apply(
        lambda row: geodesic(
            USER_LOCATION,
            (row["latitude"], row["longitude"])
        ).km,
        axis=1
    )

    return data.sort_values(
        by=["rating", "distance_km"],
        ascending=[False, True]
    ).head(5)

# -------------------------------
# UI Header
# -------------------------------
st.title("🧠 AI-Smart Nearby Places Recommendation System")
st.subheader("Mumbai City")
st.write("Select a category to get Top-5 nearby recommendations")

# -------------------------------
# Category Selection
# -------------------------------
category = st.radio(
    "Select Category",
    ["cafe", "hospital", "restaurant"],
    horizontal=True
)

# -------------------------------
# Action Button
# -------------------------------
if st.button(f"Get {category.capitalize()} Recommendations"):
    result = recommend_places(category)

    if result.empty:
        st.warning("No data available for this category")
    else:
        # -------------------------------
        # Table View
        # -------------------------------
        st.dataframe(result[["name", "rating", "distance_km"]])

        # -------------------------------
        # Map View
        # -------------------------------
        st.subheader("📍 Location View (Hover to see details)")

        map_df = result.copy()
        map_df["lat"] = map_df["latitude"]
        map_df["lon"] = map_df["longitude"]

        layer = pdk.Layer(
            "ScatterplotLayer",
            data=map_df,
            get_position="[lon, lat]",
            get_radius=140,
            get_fill_color=[255, 99, 71],
            pickable=True
        )

        view_state = pdk.ViewState(
            latitude=map_df["lat"].mean(),
            longitude=map_df["lon"].mean(),
            zoom=12
        )

        tooltip = {
            "html": """
            <b>{name}</b><br/>
            ⭐ Rating: {rating}<br/>
            📏 Distance: {distance_km} km
            """,
            "style": {"backgroundColor": "white", "color": "black"}
        }

        st.pydeck_chart(
            pdk.Deck(
                layers=[layer],
                initial_view_state=view_state,
                tooltip=tooltip
            )
        )

# -------------------------------
# Footer
# -------------------------------
st.markdown("---")
st.caption("Built with Streamlit • AI-based location recommendation system")
