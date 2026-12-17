
from unittest import result
from urllib import response
import streamlit as st
import folium
import requests
import plotly.express as px
import pandas as pd
import plotly.graph_objects as go
from streamlit_folium import st_folium

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="TerraTwin AI | Flood Intelligence",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------- PREMIUM DARK BLUE DESIGN ----------
st.markdown("""
<style>
.stApp {
    background: #071426;
    color: #E2E8F0;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

header[data-testid="stHeader"] {
    background: #071426;
}

h1, h2, h3 {
    color: #E2F3FF !important;
    font-weight: 700 !important;
}

p, label, .stMarkdown {
    color: #CBD5E1;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #172D49, #10233B);
    border: 1px solid #294765;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 5px 18px rgba(0,0,0,0.15);
}

div[data-testid="stMetricLabel"] {
    color: #93C5FD !important;
}

div[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
}

div[data-testid="stMetricDelta"] {
    color: #60A5FA !important;
}

.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(90deg, #087EA4, #0EA5E9);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    padding: 12px;
    width: 100%;
    transition: 0.2s;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: #06A6C8;
    color: white;
    border: none;
}

div[data-testid="stForm"] {
    background: #10233B;
    border: 1px solid #294765;
    border-radius: 15px;
    padding: 22px;
}

div[data-testid="stExpander"] {
    background: #10233B;
    border: 1px solid #294765;
    border-radius: 12px;
}

div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    background: #172D49;
    border-color: #345574;
}

.stSlider {
    padding-top: 10px;
}

hr {
    border-color: #294765;
}

section[data-testid="stMain"] {
    background: #071426;
}

.hero {
    background: linear-gradient(120deg, #102B49, #0A1B31);
    border: 1px solid #294765;
    border-radius: 18px;
    padding: 28px;
    margin-bottom: 22px;
}

.hero-title {
    font-size: 34px;
    font-weight: 800;
    color: #E2F3FF;
    margin-bottom: 5px;
}

.hero-subtitle {
    color: #93C5FD;
    font-size: 15px;
    letter-spacing: 1px;
}

.hero-description {
    color: #CBD5E1;
    font-size: 14px;
    margin-top: 12px;
}

.section-label {
    color: #60A5FA;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 5px;
}

.status-card {
    background: #10233B;
    border: 1px solid #294765;
    border-radius: 12px;
    padding: 14px 18px;
}

.footer-text {
    text-align: center;
    color: #64748B;
    font-size: 12px;
}
            
/* ===== TERRATWIN AI PREMIUM UI UPGRADE ===== */

/* Smooth dashboard appearance */
.stApp {
    background:
        radial-gradient(ellipse at 15% 0%, #123253 0%, transparent 35%),
        radial-gradient(ellipse at 90% 20%, #0b2944 0%, transparent 30%),
        #071426;
}

/* Premium hero banner */
.hero {
    background: linear-gradient(115deg, #123b60, #102943 55%, #0b1c32);
    border: 1px solid rgba(14, 165, 233, 0.35);
    border-radius: 20px;
    padding: 34px;
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.25);
    position: relative;
    overflow: hidden;
}

.hero-title {
    font-size: 38px;
    letter-spacing: -1px;
    text-shadow: 0 0 20px rgba(14, 165, 233, 0.2);
}

.hero-subtitle {
    color: #38BDF8;
    font-weight: 700;
}

/* Premium metric cards */
div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #193653, #10243d);
    border: 1px solid rgba(56, 189, 248, 0.22);
    border-radius: 16px;
    padding: 22px;
    transition: all 0.25s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-3px);
    border-color: #0EA5E9;
    box-shadow: 0 8px 25px rgba(14, 165, 233, 0.12);
}

/* Section headings */
h1, h2, h3 {
    letter-spacing: -0.4px;
}

h2 {
    border-bottom: 1px solid rgba(56, 189, 248, 0.15);
    padding-bottom: 10px;
}

/* Premium buttons */
.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(110deg, #0284C7, #0EA5E9, #38BDF8);
    border: 1px solid rgba(125, 211, 252, 0.25);
    border-radius: 11px;
    min-height: 45px;
    box-shadow: 0 5px 18px rgba(14, 165, 233, 0.15);
    transition: all 0.25s ease;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 24px rgba(14, 165, 233, 0.3);
}

/* Input fields */
div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    border-radius: 10px;
    transition: border-color 0.2s ease;
}

/* Form containers */
div[data-testid="stForm"] {
    background: linear-gradient(145deg, #132c47, #0e2037);
    border: 1px solid rgba(56, 189, 248, 0.2);
    border-radius: 17px;
    padding: 24px;
}

/* Expander styling */
div[data-testid="stExpander"] {
    border: 1px solid rgba(56, 189, 248, 0.2);
    border-radius: 13px;
    overflow: hidden;
}

/* Tabs */
button[data-baseweb="tab"] {
    color: #94A3B8;
    font-weight: 600;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #38BDF8;
}

/* Data tables */
div[data-testid="stDataFrame"] {
    border: 1px solid #294765;
    border-radius: 12px;
    overflow: hidden;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #102943, #071426);
    border-right: 1px solid #294765;
}

/* Dividers */
hr {
    border-color: rgba(56, 189, 248, 0.2);
    margin-top: 28px;
    margin-bottom: 28px;
}

/* Footer */
.footer-text {
    color: #7DD3FC;
    letter-spacing: 0.4px;
    opacity: 0.8;
}

</style>
""", unsafe_allow_html=True)


# ---------- BACKEND STATUS ----------
try:
    health_response = requests.get(
        f"{API_URL}/health",
        timeout=3
    )
    api_online = (
        health_response.ok
        and health_response.json().get("status") == "healthy"
    )
except (requests.RequestException, ValueError):
    api_online = False


# ---------- HEADER ----------
st.markdown("""
<div class="hero">
    <div class="hero-title">🌊 TerraTwin AI</div>
    <div class="hero-subtitle">
        CHENNAI URBAN FLOOD INTELLIGENCE PLATFORM
    </div>
    <div class="hero-description">
        Intelligent environmental risk assessment through rainfall,
        elevation, drainage and water proximity.
    </div>
</div>
""", unsafe_allow_html=True)

status_col1, status_col2 = st.columns([3, 1])

with status_col1:
    st.markdown(
        '<div class="section-label">INTELLIGENCE DASHBOARD</div>',
        unsafe_allow_html=True
    )

with status_col2:
    if api_online:
        st.success("● Backend Online")
    else:
        st.error("● Backend Offline")


# ---------- PROJECT OVERVIEW ----------
st.markdown("## 📊 Project Overview")

c1, c2, c3 = st.columns(3)

c1.metric(
    "Sample Risk Level",
    "HIGH",
    help="Illustrative demonstration value"
)

c2.metric(
    "Sample Risk Score",
    "80 / 100",
    help="Illustrative demonstration value"
)

c3.metric(
    "Monitoring City",
    "Chennai"
)

st.caption(
    "Demo overview values only. These are not live flood measurements."
)

st.divider()


# ---------- CHENNAI MAP ----------
# Existing working map preserved.
st.markdown("## 🗺️ Chennai Flood Risk Map")

m = folium.Map(
    location=[13.0827, 80.2707],
    zoom_start=11,
    tiles="OpenStreetMap"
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
        popup=f"{name}: {risk} (illustrative sample)",
        color=colors[risk],
        fill=True,
        fill_opacity=0.7
    ).add_to(m)

st_folium(m, width=None, height=480)

st.caption(
    "Map locations and risk labels are illustrative samples. "
    "They are not verified flood observations or validated risk zones."
)

st.divider()


# ---------- CHENNAI LOCATION INTELLIGENCE ----------

st.divider()

st.markdown("## 📍 Chennai Location Intelligence")

st.write(
    "Explore illustrative flood-risk information "
    "for selected Chennai locations."
)

location_data = {
    "Central Chennai": {
        "risk": "HIGH",
        "rainfall": 180,
        "elevation": 3.0,
        "drainage": 0.3,
        "water_distance": 1.0
    },
    "Velachery": {
        "risk": "HIGH",
        "rainfall": 190,
        "elevation": 2.5,
        "drainage": 0.25,
        "water_distance": 0.8
    },
    "Adyar": {
        "risk": "MODERATE",
        "rainfall": 140,
        "elevation": 5.0,
        "drainage": 0.6,
        "water_distance": 0.5
    },
    "Anna Nagar": {
        "risk": "LOW",
        "rainfall": 90,
        "elevation": 8.0,
        "drainage": 0.8,
        "water_distance": 3.0
    }
}

selected_location = st.selectbox(
    "Select Chennai Location",
    list(location_data.keys())
)

location = location_data[selected_location]

st.markdown(f"### 🏙️ {selected_location}")

loc1, loc2, loc3, loc4 = st.columns(4)

loc1.metric("Rainfall Sample", f"{location['rainfall']} mm")
loc2.metric("Elevation Sample", f"{location['elevation']} m")
loc3.metric("Drainage Sample", f"{location['drainage']:.2f}")
loc4.metric("Water Distance Sample", f"{location['water_distance']} km")

risk = location["risk"]

if risk == "HIGH":
    st.error("🔴 Illustrative HIGH RISK")
elif risk == "MODERATE":
    st.warning("🟠 Illustrative MODERATE RISK")
else:
    st.success("🟢 Illustrative LOW RISK")

st.caption(
    "Location values are manually defined demonstration data. "
    "They are not live sensor readings or verified geographic measurements."
)

# ---------- ENVIRONMENTAL ANALYTICS ----------

st.header("📈 Environmental Intelligence")

st.caption(
    "Experimental flood-risk scoring factor distribution."
)

col1, col2 = st.columns(2)

with col1:
    st.metric("🌧️ Rainfall", "40%")
    st.progress(0.40)
    st.caption("Rainfall intensity")

    st.metric("🚰 Drainage", "20%")
    st.progress(0.20)
    st.caption("Drainage condition")

with col2:
    st.metric("⛰️ Elevation", "20%")
    st.progress(0.20)
    st.caption("Terrain elevation")

    st.metric("🌊 Water Proximity", "20%")
    st.progress(0.20)
    st.caption("Distance from water bodies")

st.info(
    "Rainfall: 40% | Elevation: 20% | "
    "Drainage: 20% | Water Proximity: 20%"
)

st.caption(
    "Illustrative heuristic weights only. "
    "Not scientifically validated."
)

st.divider()





# ---------- DATA VISUALIZATION ----------

st.divider()

st.header("📊 Flood Intelligence Analytics")

st.caption(
    "Explore environmental scoring weights and illustrative "
    "Chennai location risk comparisons."
)

# ---------- CHART 1: ENVIRONMENTAL FACTORS ----------

st.subheader("🌧️ Environmental Factor Analysis")

factor_data = pd.DataFrame({
    "Environmental Factor": [
        "Rainfall",
        "Elevation",
        "Drainage",
        "Water Proximity"
    ],
    "Configured Weight": [40, 20, 20, 20]
})



fig = px.bar(
    factor_data,
    x="Environmental Factor",
    y="Configured Weight",
    color="Configured Weight",
    text="Configured Weight",
    color_continuous_scale=[
        "#0B2945",
        "#075985",
        "#0284C7",
        "#0EA5E9",
        "#38BDF8"
    ],
    title="Environmental Scoring Weight Distribution"
)


st.subheader("🌧️ Environmental Factor Analysis")

factor_data = pd.DataFrame({
    "Environmental Factor": [
        "Rainfall",
        "Elevation",
        "Drainage",
        "Water Proximity"
    ],
    "Configured Weight": [40, 20, 20, 20]
})

fig = px.bar(
    factor_data,
    x="Environmental Factor",
    y="Configured Weight",
    color="Configured Weight",
    text="Configured Weight",
    color_continuous_scale=[
        "#0B2945",
        "#075985",
        "#0284C7",
        "#0EA5E9",
        "#38BDF8"
    ],
    title="Environmental Scoring Weight Distribution"
)

fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#E2F3FF"),
    title_font=dict(size=20, color="#E2F3FF"),
    xaxis_title="Environmental Factors",
    yaxis_title="Configured Weight (%)",
    yaxis=dict(range=[0, 50]),
    coloraxis_showscale=False,
    margin=dict(l=20, r=20, t=65, b=30)
)

fig.update_traces(
    texttemplate="%{text:.0f}%",
    textposition="outside",
    marker_line_width=0,
    textfont=dict(color="#E2F3FF", size=14)
)

st.plotly_chart(fig, use_container_width=True)



# ---------- CHART 2: CHENNAI LOCATION COMPARISON ----------

st.subheader("📍 Chennai Location Risk Comparison")

location_chart = pd.DataFrame({
    "Location": [
        "Central Chennai",
        "Velachery",
        "Adyar",
        "Anna Nagar"
    ],
    "Illustrative Risk Score": [80, 85, 55, 30],
    "Risk Level": [
        "HIGH",
        "HIGH",
        "MODERATE",
        "LOW"
    ]
})

fig2 = px.bar(
    location_chart,
    x="Location",
    y="Illustrative Risk Score",
    color="Risk Level",
    text="Illustrative Risk Score",
    color_discrete_map={
        "HIGH": "#EF4444",
        "MODERATE": "#F59E0B",
        "LOW": "#22C55E"
    },
    title="Illustrative Flood Risk Across Chennai Locations",
    hover_data=["Risk Level"]
)

fig2.update_traces(
    textposition="outside"
)

fig2.update_layout(
    template="plotly_dark",
    paper_bgcolor="#071426",
    plot_bgcolor="#071426",
    font=dict(color="#E2F3FF"),
    yaxis=dict(
        title="Illustrative Risk Index",
        range=[0, 105]
    ),
    xaxis_title="Chennai Locations",
    showlegend=True,
    margin=dict(l=20, r=20, t=65, b=20)
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# ---------- ANALYTICS NOTICE ----------

st.info(
    "These visualizations use configured heuristic weights "
    "and illustrative location values. They are not live "
    "environmental measurements or validated flood predictions."
)

st.divider()

# ---------- END DATA VISUALIZATION ----------

# ---------- FLOOD RISK PREDICTION ----------
st.markdown("## 🤖 Flood Risk Assessment")

st.write(
    "Enter environmental conditions below to calculate "
    "an experimental flood-risk score."
)

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🌧️ Weather & Terrain")

        rainfall = st.number_input(
            "Rainfall (mm)",
            min_value=0.0,
            max_value=500.0,
            value=180.0
        )

        elevation = st.number_input(
            "Elevation (m)",
            min_value=0.0,
            max_value=100.0,
            value=3.0
        )

    with col2:
        st.markdown("### 🚰 Infrastructure & Water")

        drainage = st.slider(
            "Drainage Score",
            min_value=0.0,
            max_value=1.0,
            value=0.3,
            help="0 = Poor drainage, 1 = Good drainage"
        )

        water_distance = st.number_input(
            "Distance from water body (km)",
            min_value=0.0,
            max_value=20.0,
            value=1.0
        )

    submitted = st.form_submit_button(
        "🌊 ANALYZE FLOOD RISK"
    )


# ---------- PREDICTION RESULT ----------

# ---------- PREDICTION RESULT ----------
if submitted:

    payload = {
        "rainfall_mm": rainfall,
        "elevation_m": elevation,
        "drainage_score": drainage,
        "water_distance_km": water_distance
    }

    try:
        with st.spinner("Analyzing environmental conditions..."):

            response = requests.post(
                f"{API_URL}/predict-risk",
                json=payload,
                timeout=10
            )

            response.raise_for_status()
            result = response.json()
            st.session_state["baseline_inputs"] = payload
            st.session_state["baseline_result"] = result

        st.divider()

        st.markdown("## 🎯 Flood Risk Intelligence Report")
        st.caption("Experimental assessment generated by TerraTwin AI")

        risk = result["risk_level"]
        score = float(result["risk_score"])

        # Risk status colors
        risk_colors = {
            "HIGH": "#EF4444",
            "MODERATE": "#F59E0B",
            "LOW": "#22C55E"
        }

        risk_color = risk_colors.get(risk, "#60A5FA")

        # Result cards
        score_col, risk_col = st.columns(2)

        with score_col:
            st.metric(
                "Flood Risk Score",
                f"{score:.1f} / 100"
            )

            st.progress(
                min(max(score / 100, 0.0), 1.0)
            )

        with risk_col:
            st.markdown(
                f"""
                <div style="
                    background:#142A43;
                    border:1px solid {risk_color};
                    border-radius:14px;
                    padding:18px;
                    min-height:105px;
                ">
                    <div style="color:#94A3B8;font-size:13px;">
                        ASSESSED RISK LEVEL
                    </div>
                    <div style="
                        color:{risk_color};
                        font-size:27px;
                        font-weight:800;
                        margin-top:10px;
                    ">
                        ● {risk} RISK
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        # Input summary
        st.markdown("### 🌍 Environmental Conditions")

        a, b, c, d = st.columns(4)

        a.metric("Rainfall", f"{rainfall:.1f} mm")
        b.metric("Elevation", f"{elevation:.1f} m")
        c.metric("Drainage", f"{drainage:.2f}")
        d.metric("Water Distance", f"{water_distance:.1f} km")

        # Recommendation
        st.markdown("### 📋 Recommended Action")

        st.info(result["recommendation"])

        # Risk breakdown
        st.markdown("### 📊 Risk Factor Breakdown")

        breakdown = result.get("score_breakdown", {})

        if breakdown:

            for name, value in breakdown.items():

                points = float(value)

                st.markdown(
                    f"**{name.replace('_', ' ').title()}**"
                )

                st.progress(
                    min(max(points / 100, 0.0), 1.0)
                )

                st.caption(f"{points:.1f} risk points")

        # Disclaimer
        st.caption(
            result.get("notice", "")
        )

        st.warning(
            "This is an experimental heuristic assessment. "
            "It is not a validated real-world flood forecast."
        )

    except requests.RequestException as e:
        st.error(f"Backend API connection failed: {e}")

    except (KeyError, ValueError, TypeError):
        st.error(
            "Unexpected API response. Please check the backend output."
        )


           

        



# ---------- PREDICTION ANALYTICS ----------

saved_result = st.session_state.get("baseline_result")

if saved_result:

    st.divider()

    st.header("🎯 Prediction Analytics")

    st.caption(
        "Visual analysis of the latest backend prediction."
    )

    current_score = float(saved_result["risk_score"])
    current_level = saved_result["risk_level"]

    gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=current_score,
            number={
                "suffix": " / 100",
                "font": {"color": "#E2F3FF", "size": 35}
            },
            title={
                "text": "Flood Risk Score",
                "font": {"color": "#E2F3FF", "size": 20}
            },
            gauge={
                "axis": {
                    "range": [0, 100],
                    "tickcolor": "#CBD5E1"
                },
                "bar": {"color": "#0EA5E9"},
                "bgcolor": "#10233B",
                "bordercolor": "#294765",
                "steps": [
                    {"range": [0, 30], "color": "#14532D"},
                    {"range": [30, 60], "color": "#854D0E"},
                    {"range": [60, 100], "color": "#7F1D1D"}
                ]
            }
        )
    )

    gauge.update_layout(
        template="plotly_dark",
        paper_bgcolor="#071426",
        font_color="#E2F3FF",
        height=300,
        margin=dict(l=30, r=30, t=70, b=20)
    )

    st.plotly_chart(
        gauge,
        use_container_width=True
    )

    if current_level == "HIGH":
        st.error(f"🔴 Current Assessment: {current_level}")
    elif current_level == "MODERATE":
        st.warning(f"🟠 Current Assessment: {current_level}")
    else:
        st.success(f"🟢 Current Assessment: {current_level}")

    st.caption(
        "Gauge displays the experimental score returned "
        "by the FastAPI backend, not a live sensor measurement."
    )

# ---------- WHAT-IF SCENARIO SIMULATOR ----------

st.divider()

st.markdown("## 🔬 What-If Flood Scenario Simulator")

st.write(
    "Change environmental conditions and compare the "
    "simulated risk with your original prediction."
)

baseline_inputs = st.session_state.get("baseline_inputs")
baseline_result = st.session_state.get("baseline_result")

if baseline_inputs and baseline_result:

    with st.form("scenario_form"):

        st.markdown("### Modify Scenario Conditions")

        sc1, sc2 = st.columns(2)

        with sc1:
            scenario_rainfall = st.number_input(
                "Scenario Rainfall (mm)",
                min_value=0.0,
                max_value=500.0,
                value=float(baseline_inputs["rainfall_mm"])
            )

            scenario_elevation = st.number_input(
                "Scenario Elevation (m)",
                min_value=0.0,
                max_value=100.0,
                value=float(baseline_inputs["elevation_m"])
            )

        with sc2:
            scenario_drainage = st.slider(
                "Scenario Drainage Score",
                min_value=0.0,
                max_value=1.0,
                value=float(baseline_inputs["drainage_score"])
            )

            scenario_water = st.number_input(
                "Scenario Water Distance (km)",
                min_value=0.0,
                max_value=20.0,
                value=float(baseline_inputs["water_distance_km"])
            )

        simulate = st.form_submit_button(
            "🚀 RUN WHAT-IF SIMULATION"
        )

    if simulate:

        scenario_payload = {
            "rainfall_mm": scenario_rainfall,
            "elevation_m": scenario_elevation,
            "drainage_score": scenario_drainage,
            "water_distance_km": scenario_water
        }

        try:
            with st.spinner("Running scenario simulation..."):

                scenario_response = requests.post(
                    f"{API_URL}/predict-risk",
                    json=scenario_payload,
                    timeout=10
                )

                scenario_response.raise_for_status()
                scenario_result = scenario_response.json()

            original_score = float(
                baseline_result["risk_score"]
            )

            new_score = float(
                scenario_result["risk_score"]
            )

            difference = new_score - original_score

            st.markdown("### 📊 Scenario Comparison")

            old_col, new_col, change_col = st.columns(3)

            old_col.metric(
                "Original Risk",
                f"{original_score:.1f}/100"
            )

            new_col.metric(
                "Simulated Risk",
                f"{new_score:.1f}/100"
            )

            change_col.metric(
                "Score Difference",
                f"{difference:+.1f}",
                delta=f"{difference:+.1f}"
            )

            st.markdown("---")
            st.markdown("### 🧠 Scenario Impact Interpretation")

            if difference > 0:
                st.warning(
                    f"Flood risk score increased by {difference:.1f} "
                    "points compared with the original scenario. "
                    "The modified conditions produced a higher experimental risk score."
                )

            elif difference < 0:
                st.success(
                    f"Flood risk score decreased by {abs(difference):.1f} "
                    "points compared with the original scenario. "
                    "The modified conditions produced a lower experimental risk score."
                )

            else:
                st.info(
                    "No change in the experimental flood risk score "
                    "compared with the original scenario."
                )

            st.caption(
                "Interpretation is based on experimental heuristic scoring, "
                "not a scientifically validated flood forecast."
            )

            


            # ---------- ORIGINAL VS SIMULATED CHART ----------

            comparison_data = pd.DataFrame({
                "Scenario": ["Original Risk", "Simulated Risk"],
                "Risk Score": [original_score, new_score],
                "Risk Level": [
                    baseline_result["risk_level"],
                    scenario_result["risk_level"]
                ]
            })

            comparison_fig = px.bar(
                comparison_data,
                x="Scenario",
                y="Risk Score",
                color="Risk Level",
                text="Risk Score",
                color_discrete_map={
                    "HIGH": "#EF4444",
                    "MODERATE": "#F59E0B",
                    "LOW": "#22C55E"
                },
                title="Original vs Simulated Flood Risk"
            )

            comparison_fig.update_traces(
                texttemplate="%{text:.1f}",
                textposition="outside"
            )

            comparison_fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="#071426",
                plot_bgcolor="#071426",
                font_color="#E2F3FF",
                yaxis={
                    "title": "Flood Risk Score",
                    "range": [0, 110]
                },
                showlegend=True
            )

            st.plotly_chart(
                comparison_fig,
                use_container_width=True
            )


            if difference > 0:
                st.error(
                    "⚠️ Simulated risk score increased."
                )
            elif difference < 0:
                st.success(
                    "✅ Simulated risk score decreased."
                )
            else:
                st.info(
                    "Risk score remained unchanged."
                )

            st.write(
                f"Original risk level: "
                f"**{baseline_result['risk_level']}**"
            )

            st.write(
                f"Simulated risk level: "
                f"**{scenario_result['risk_level']}**"
            )

            st.caption(
                "Scenario comparison uses the same experimental "
                "heuristic backend. It does not represent a "
                "validated real-world flood forecast."
            )

        except requests.RequestException as e:
            st.error(f"Simulation API error: {e}")

else:
    st.info(
        "Run your first flood-risk prediction above to "
        "activate the What-If Simulator."
    )

# ---------- FOOTER ----------
st.divider()

st.markdown("""
<div class="footer-text">
    <b>🌊 TerraTwin AI</b><br>
    Chennai Urban Flood Intelligence Platform<br><br>
    Hackathon Experimental Prototype |
    Built with Python, FastAPI, Streamlit & Folium
</div>
""", unsafe_allow_html=True)

st.caption(
    "Disclaimer: Experimental heuristic scoring prototype. "
    "Not a trained or validated AI model, and not an operational "
    "flood forecasting system. All map markers and sample values "
    "are illustrative."
)
