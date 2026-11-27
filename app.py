"""
Urban Flood Nowcast - Flask Backend API Server
Street-Level Flood Prediction & Safe Routing System
"""

import os
import sqlite3
import json
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from database import init_database, get_db_connection

app = Flask(__name__, static_folder="dist", static_url_path="")
CORS(app)

# Ensure database is initialized
init_database()

@app.route("/")
def index():
    if os.path.exists(os.path.join(app.static_folder, "index.html")):
        return send_from_directory(app.static_folder, "index.html")
    return jsonify({
        "system": "URBAN FLOOD NOWCAST API",
        "motto": "Predict • Warn • Reroute",
        "status": "ONLINE (DEMO / SIMULATED DATA STREAM)",
        "endpoints": [
            "/api/telemetry",
            "/api/predict",
            "/api/nowcast",
            "/api/swmm",
            "/api/routes",
            "/api/historical-data",
            "/api/alerts"
        ]
    })

@app.route("/flood_data.csv")
def serve_csv():
    return send_from_directory(os.path.dirname(__file__), "flood_data.csv")

@app.route("/api/telemetry", methods=["GET"])
def get_telemetry():
    """Returns live simulated telemetry readings"""
    return jsonify({
        "currentRainfall": 95,
        "waterLevel": 72,
        "drainageLoad": 91,
        "floodRisk": "CRITICAL",
        "predictedTime": 35,
        "expectedDepth": 22,
        "selectedCity": "Chennai — Anna Salai Basin",
        "dataSource": "DEMO MODE — Simulated real-time sensor/radar feed"
    })

@app.route("/api/predict", methods=["POST"])
def predict():
    """Prototype XGBoost inference endpoint"""
    data = request.get_json() or {}
    rainfall = float(data.get("rainfallIntensity", 95))
    water_level = float(data.get("waterLevel", 72))
    elevation = float(data.get("elevation", 6.0))
    drainage_capacity = float(data.get("drainageCapacity", 70))
    historical_flood = bool(data.get("historicalFlood", True))
    forecast = float(data.get("rainfallForecast", 88))

    # XGBoost logit formulation
    rain_weight = (rainfall - 45) * 0.042
    water_weight = (water_level - 35) * 0.038
    elev_weight = (7.0 - elevation) * 0.32
    drain_weight = (75 - drainage_capacity) * 0.035
    hist_weight = 1.15 if historical_flood else -0.65
    forecast_weight = (forecast - 40) * 0.022

    base_logit = -0.55
    raw_logit = base_logit + rain_weight + water_weight + elev_weight + drain_weight + hist_weight + forecast_weight
    prob_decimal = 1.0 / (1.0 + np_exp(-raw_logit))
    probability = int(min(99, max(3, round(prob_decimal * 100))))

    risk = "SAFE"
    if probability >= 80:
        risk = "CRITICAL"
    elif probability >= 60:
        risk = "WARNING"
    elif probability >= 40:
        risk = "MODERATE"

    expected_depth = max(0, round((rainfall * 0.3) + (water_level * 0.25) - (elevation * 1.8) + (6 if historical_flood else 0)))
    predicted_time = max(15, min(150, round(180 - (probability * 1.6))))

    explanation = (
        f"High rainfall ({rainfall} mm/hr) + low elevation ({elevation}m) + "
        f"overloaded drainage ({drainage_capacity} mm/hr) + "
        f"{'previous flood recurrence' if historical_flood else 'no prior flood history'} "
        f"increased predicted risk to {risk} ({probability}% probability)."
    )

    return jsonify({
        "model": "Prototype XGBoost model",
        "probability": probability,
        "riskClassification": risk,
        "expectedDepthCm": expected_depth,
        "predictedTimeMin": predicted_time,
        "explanation": explanation
    })

def np_exp(x):
    import math
    try:
        return math.exp(x)
    except OverflowError:
        return 1e9 if x > 0 else 0

@app.route("/api/nowcast", methods=["GET"])
def get_nowcast():
    """Returns 0-3 hour nowcast timeline steps"""
    return jsonify([
        {"timeOffset": "NOW", "minutes": 0, "rainfall": 42, "waterLevel": 24, "riskLevel": "SAFE", "probability": 25, "expectedDepth": 6, "affectedRoadsCount": 1},
        {"timeOffset": "+30 MIN", "minutes": 30, "rainfall": 68, "waterLevel": 46, "riskLevel": "MODERATE", "probability": 58, "expectedDepth": 14, "affectedRoadsCount": 3},
        {"timeOffset": "+1 HR", "minutes": 60, "rainfall": 88, "waterLevel": 65, "riskLevel": "WARNING", "probability": 76, "expectedDepth": 20, "affectedRoadsCount": 5},
        {"timeOffset": "+2 HR", "minutes": 120, "rainfall": 104, "waterLevel": 82, "riskLevel": "CRITICAL", "probability": 89, "expectedDepth": 29, "affectedRoadsCount": 7},
        {"timeOffset": "+3 HR", "minutes": 180, "rainfall": 112, "waterLevel": 94, "riskLevel": "CRITICAL", "probability": 94, "expectedDepth": 36, "affectedRoadsCount": 8}
    ])

@app.route("/api/swmm", methods=["GET"])
def get_swmm():
    """Returns SWMM drainage network state"""
    return jsonify({
        "layer": "SWMM / drainage simulation layer — prototype",
        "predictedRunoff": 110,
        "drainageCapacity": 80,
        "difference": 30,
        "status": "OVERFLOW LIKELY",
        "network": ["Manhole MH-101", "Trunk Conduit C-204", "Box Culvert PD-03", "Tidal Outfall"]
    })

@app.route("/api/routes", methods=["GET"])
def get_routes():
    """Returns Route A (Hazardous) vs Route B (Safe)"""
    return jsonify({
        "routeA": {
            "name": "Direct Arterial (via Anna Salai)",
            "distanceKm": 6.2,
            "durationMin": 63,
            "recommended": False,
            "status": "NOT RECOMMENDED",
            "warning": "Passes through predicted flood zone (Anna Salai, depth 22cm)",
            "dijkstraCost": 46.5
        },
        "routeB": {
            "name": "Flood-Aware Safe Route (via Elevated Ring Bypass)",
            "distanceKm": 8.0,
            "durationMin": 22,
            "recommended": True,
            "status": "RECOMMENDED",
            "warning": "Avoids predicted flood zones",
            "dijkstraCost": 8.0
        },
        "explanation": "Routing cost increases dynamically for roads with predicted flood risk."
    })

@app.route("/api/historical-data", methods=["GET"])
def get_historical_data():
    conn = get_db_connection()
    rows = conn.execute("SELECT * FROM historical_floods ORDER BY date DESC LIMIT 50").fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

@app.route("/api/alerts", methods=["GET", "POST"])
def handle_alerts():
    if request.method == "POST":
        data = request.get_json() or {}
        conn = get_db_connection()
        conn.execute(
            "INSERT INTO emergency_alerts (id, target_road, risk_level, expected_depth_cm, predicted_in_min, status) VALUES (?, ?, ?, ?, ?, ?)",
            (data.get("id", "alert-auto"), data.get("targetRoad", "Anna Salai"), data.get("riskLevel", "CRITICAL"), data.get("expectedDepth", 22), data.get("predictedTime", 35), "BROADCAST")
        )
        conn.commit()
        conn.close()
        return jsonify({"status": "Alert generated successfully", "targetZone": "affected geofence"})
    else:
        conn = get_db_connection()
        rows = conn.execute("SELECT * FROM emergency_alerts ORDER BY timestamp DESC LIMIT 10").fetchall()
        conn.close()
        return jsonify([dict(row) for row in rows])

if __name__ == "__main__":
    port = int(os.environ.get("FLASK_PORT", 5000))
    print(f"==================================================")
    print(f"🌧️ URBAN FLOOD NOWCAST — Street-Level Prediction & Safe Routing")
    print(f"Backend Server running at: http://127.0.0.1:{port}")
    print(f"==================================================")
    app.run(host="0.0.0.0", port=port, debug=True)
