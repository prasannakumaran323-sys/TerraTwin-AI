
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="TerraTwin AI",
    description="AI-powered Urban Flood Intelligence Platform",
    version="1.0.0"
)


class FloodInput(BaseModel):
    rainfall_mm: float = Field(ge=0, le=500)
    elevation_m: float = Field(ge=0, le=100)
    drainage_score: float = Field(ge=0, le=1)
    water_distance_km: float = Field(ge=0, le=20)


@app.get("/")
def home():
    return {
        "project": "TerraTwin AI",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/about")
def about():
    return {
        "city": "Chennai",
        "mission": "Urban Flood Intelligence"
    }


@app.post("/predict-risk")
def predict_risk(data: FloodInput):

    rainfall_risk = min(data.rainfall_mm / 200, 1) * 40

    elevation_risk = max(
        0, (10 - data.elevation_m) / 10
    ) * 20

    drainage_risk = (1 - data.drainage_score) * 20

    water_risk = max(
        0, (5 - data.water_distance_km) / 5
    ) * 20

    score = round(
        rainfall_risk
        + elevation_risk
        + drainage_risk
        + water_risk,
        2
    )

    if score >= 70:
        risk = "HIGH"
        recommendation = "Prioritize flood preparedness and inspect drainage."
    elif score >= 40:
        risk = "MODERATE"
        recommendation = "Monitor rainfall and drainage conditions."
    else:
        risk = "LOW"
        recommendation = "Continue routine monitoring."

    return {
        "project": "TerraTwin AI",
        "risk_score": score,
        "risk_level": risk,
        "recommendation": recommendation,
        "score_breakdown": {
            "rainfall": round(rainfall_risk, 2),
            "elevation": round(elevation_risk, 2),
            "drainage": round(drainage_risk, 2),
            "water_proximity": round(water_risk, 2)
        },
        "notice": "Experimental heuristic prototype. Not a validated real-world flood forecast."
    }
