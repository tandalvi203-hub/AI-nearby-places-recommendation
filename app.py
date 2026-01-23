import streamlit as st
import pandas as pd
from geopy.distance import geodesic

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
# User Location (Fixed for Mumbai demo)
# -------------------------------
USER_LOCATION = (19.0760, 72.8777)  # Mumbai center

# -------------------------------
# Recommendation Logic
# -------------------------------
def recommend_places(category):
    data = df[df["category"] == category].copy()

    if data.empty:
        return None

    data["distance_km"] = data.apply(
        lambda row: geodesic(
            USER_LOCATION,
            (row["latitude"], row["longitude"])
        ).km,
        axis=1
    )

    top5 = data.sort_values(
        by=["rating", "distance_km"],
        ascending=[False, True]
    ).head(5)

    return top5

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

button_label = f"Get {category.capitalize()} Recommendations"

# -------------------------------
# Action Button
# -------------------------------
if st.button(button_label):

    result = recommend_places(category)

    if result is None:
        st.error("No data available for this category")
    else:
        # -------------------------------
        # Display Table
        # -------------------------------
        st.subheader("📊 Top-5 Recommended Places")

        display_df = result[["name", "rating", "distance_km"]]
        st.dataframe(display_df, use_container_width=True)

        # -------------------------------
        # Map View
        # -------------------------------
        import pydeck as pdk

st.subheader("📍 Location View (Hover to see details)")

map_df = result.copy()
map_df["lat"] = map_df["latitude"]
map_df["lon"] = map_df["longitude"]

layer = pdk.Layer(
    "ScatterplotLayer",
    data=map_df,
    get_position="[lon, lat]",
    get_radius=120,
    get_fill_color=[255, 99, 71],  # tomato red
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
    "style": {
        "backgroundColor": "white",
        "color": "black"
    }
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
