# TerraTwin AI

AI-Powered Urban Flood Intelligence Platform for Chennai.

## Features
- FastAPI flood-risk assessment API
- Streamlit dashboard
- Interactive Chennai map with illustrative sample markers
- Risk score and recommendations

## Technology
Python, FastAPI, Streamlit, Pandas, NumPy, Scikit-learn, Folium.

## Setup
Create and activate a virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Start backend:

    python -m uvicorn backend.app.main:app --reload

Start dashboard in another terminal:

    streamlit run frontend/dashboard.py

API docs: http://127.0.0.1:8000/docs
Dashboard: http://localhost:8501

## Risk Scoring
The prototype uses rainfall (40%), elevation (20%), drainage (20%), and water proximity (20%) to calculate a heuristic risk score.

## Disclaimer
This is an experimental hackathon prototype, not a trained or validated AI model or an operational flood forecast. Map markers and sample values are illustrative, not verified flood observations.
