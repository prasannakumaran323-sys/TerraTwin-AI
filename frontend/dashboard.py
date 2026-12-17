
import streamlit as st
import folium
from streamlit_folium import st_folium

st.set_page_config(
    page_title="TerraTwin AI",
    page_icon="🌊",
    layout="wide"
)

st.title("🌊 TerraTwin AI")
st.subheader("Chennai Urban Flood Intelligence")

st.success("AI Flood Risk Dashboard Active")

c1, c2, c3 = st.columns(3)
c1.metric("Sample Risk", "HIGH")
c2.metric("Risk Score", "80/100")
c3.metric("Monitoring Area", "Chennai")

st.markdown("## 🗺️ Interactive Chennai Map")

m = folium.Map(
    location=[13.0827, 80.2707],
    zoom_start=11
)

places = [
    ("Central Chennai", 13.0827, 80.2707, "HIGH"),
    ("Adyar", 13.0067, 80.2206, "MODERATE"),
    ("Velachery", 12.9750, 80.2210, "HIGH"),
    ("Anna Nagar", 13.0850, 80.2101, "LOW")
]

colors = {
    "HIGH": "red",
    "MODERATE": "orange",
    "LOW": "green"
}

for name, lat, lon, risk in places:
    folium.CircleMarker(
        location=[lat, lon],
        radius=10,
        popup=f"{name}: {risk} (sample)",
        color=colors[risk],
        fill=True
    ).add_to(m)

st_folium(m, width=None, height=500)

st.caption(
    "Demo locations and synthetic risk labels. "
    "Not real-time flood observations."
)

st.markdown("---")
st.header("🤖 AI Flood Risk Prediction")

rainfall = st.number_input(
    "Rainfall (mm)", min_value=0.0, value=180.0
)

elevation = st.number_input(
    "Elevation (m)", min_value=0.0, value=3.0
)

drainage = st.slider(
    "Drainage Score", 0.0, 1.0, 0.3
)

water_distance = st.number_input(
    "Distance from water body (km)",
    min_value=0.0,
    value=1.0
)

if st.button("Predict Flood Risk 🌊"):
    import requests

    payload = {
        "rainfall_mm": rainfall,
        "elevation_m": elevation,
        "drainage_score": drainage,
        "water_distance_km": water_distance
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict-risk",
            json=payload,
            timeout=10
        )

        response.raise_for_status()
        result = response.json()

        st.metric("Risk Score", f'{result["risk_score"]}/100')
        st.subheader(f'Risk Level: {result["risk_level"]}')
        st.info(result["recommendation"])

        st.caption(result.get("notice", ""))

    except requests.RequestException as e:
        st.error(f"API connection failed: {e}")
