# 🌧️ URBAN FLOOD NOWCAST
### Street-Level Flood Prediction & Safe Routing System
> **Motto:** *“Predict • Warn • Reroute”*  
> **Project Presentation Competition Prototype**

---

## 📌 Executive Summary
**Urban Flood Nowcast** is a modern disaster-management web prototype demonstrating street-level urban inundation forecasting (0–3 hours ahead) and dynamic safe-rerouting for citizens and emergency services.

The system tells one unified, life-saving story:
> **Rainfall is detected ➔ the system analyses terrain and drainage ➔ XGBoost predicts street-level flooding ➔ GIS shows where it will happen ➔ people receive an actionable warning ➔ the system recommends a safer route.**

---

## 🌟 Key Functional Highlights

1. **Page 1: Real-Time Command Dashboard**
   - Live telemetry cards: Current Rainfall (95 mm/hr), Water Level (72 cm), Drainage Load (91%), Flood Risk (HIGH / CRITICAL), Predicted In (35 minutes).
   - Auto-updating telemetry every 10–15 seconds with simulated variations.
   - Interactive `Refresh Data` button.

2. **Page 2: Live GIS Flood Map (Leaflet + OpenStreetMap)**
   - Interactive color-coded road risk overlays: 🟢 Safe, 🟡 Moderate, 🟠 Warning, 🔴 Critical.
   - Detailed road popups (Anna Salai, Mission Street, Beach Road, etc.) showing rainfall, flood probability, expected depth, predicted time, and drainage status.
   - GIS layer toggles: Flood Risk, Predicted Depth inundation buffers, Drainage Network conduits, and Safe Routes.

3. **Page 3: 0–3 Hour Nowcast**
   - High-resolution timeline: `NOW` ➔ `+30 MIN` ➔ `+1 HR` ➔ `+2 HR` ➔ `+3 HR`.
   - Dynamic line chart tracking water depth progression and rainfall forecast.
   - Explanatory banner: *“Nowcasting predicts near-future flood conditions using current and forecast data.”*

4. **Page 4: 4-Way Multimodal Data Fusion**
   - 4 Input Cards: Real-Time Sensor Data, Historical Inundation Records, DEM Elevation LiDAR, and Subsurface Drainage Network.
   - Animated visual pipeline: Sources ➔ Data Processing ➔ Prediction.
   - Live viewer for `flood_data.csv` (real CSV dataset with historical monsoon inundation records).

5. **Page 5: AI Flood Prediction (Prototype XGBoost Model)**
   - Supervised gradient-boosted decision tree inference lab.
   - Interactive sliders for rainfall intensity, water level, DEM elevation, drainage capacity, historical flood recurrence, and forecast.
   - Feature attribution (SHAP-inspired) and plain-English model decision rationale.
   - Clearly labeled: *“Prototype XGBoost model”*.

6. **Page 6: SWMM-Inspired Drainage & Runoff Simulation**
   - Runoff vs Capacity: Runoff (110 mm/hr), Capacity (80 mm/hr), Difference (+30 mm/hr) ➔ ⚠️ OVERFLOW LIKELY.
   - Animated fluid-conduit schematic: Manhole ➔ Trunk Pipe ➔ Box Culvert ➔ Outfall.
   - Pipe surcharge ratio and hydraulic backpressure indicators.

7. **Page 7: Public Emergency Alert System**
   - `🚨 GENERATE FLOOD ALERT` button triggers instant warning.
   - Authentic broadcast preview: *“Flooding is predicted near Anna Salai within 35 min. Expected depth: 22 cm. Risk: HIGH. Avoid this road. [VIEW SAFER ROUTE]”*.
   - Multi-channel delivery simulation: Mobile Push, SMS Broadcast, Web Banner, and Authority CAD.

8. **Page 8: Flood-Aware Safe Routing (Dijkstra / A*)**
   - Origin & Destination selector.
   - Route A (Direct, passes Anna Salai flood zone, ⚠️ NOT RECOMMENDED).
   - Route B (Elevated bypass, avoids flood zones, 🟢 RECOMMENDED).
   - Mathematical graph-cost explanation: *“Routing cost increases dynamically for roads with predicted flood risk.”*

9. **Page 9: Authority / Emergency Response Dashboard**
   - Critical Zones (3), Affected Roads (7), Overloaded Drains (4), Active Alerts (126).
   - Priority location ranking with one-click GIS locator.
   - Tactical deployments: Ambulance clearway allocation, NDRF de-watering pumps, and road closure barricade orders.

10. **Page 10: End-to-End System Architecture**
    - Comprehensive visual pipeline diagram mapping data ingestion to actionable outcomes.

11. **Interactive Scenario Simulator (Stages 1 to 7)**
    - Auto-progression or manual step-through: Normal ➔ Heavy Rain ➔ Drainage Stress ➔ Flood Prediction ➔ GIS Red Overlays ➔ Public Alert ➔ Safe Rerouting.

12. **Presentation Mode (&lt; 3 Min Pitch)**
    - Condensed executive view for competition judges highlighting the 6 core presentation pillars.

---

## 💻 Tech Stack
- **Frontend:** React 19, TypeScript, Tailwind CSS, Leaflet, Lucide Icons
- **Backend:** Python Flask, Flask-CORS
- **Machine Learning:** XGBoost / Scikit-Learn
- **Database:** SQLite (`urban_flood.db`)
- **Mapping:** Leaflet + OpenStreetMap / CartoDB Dark Matter
- **Data Source:** `flood_data.csv` local historical dataset

---

## 🚀 Local Setup & Run Instructions

### Option 1: Run with Python Flask Backend (Simple 1-Line Command)

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize Database & Train Prototype Model (optional, automated on startup):**
   ```bash
   python database.py
   python model_train.py
   ```

3. **Start the Flask Server:**
   ```bash
   python app.py
   ```

4. **Access the application in your browser:**
   ```
   http://127.0.0.1:5000
   ```

---

### Option 2: Run in Modern React Development Mode (Port 3000)

1. **Install Node packages:**
   ```bash
   npm install
   ```

2. **Start Vite Development Server:**
   ```bash
   npm run dev
   ```

3. **Open:**
   ```
   http://localhost:3000
   ```

---

## 🛡️ Data Integrity & Demo Disclosure
- **Demonstration Prototype:** This is a project presentation prototype designed for competition demonstration.
- **Simulated Sensor Feed:** Labeled with the prominent `DEMO / SIMULATED DATA` badge. Real IoT sensors, AWS/Doppler radar APIs, and SCADA telemetry can plug into the existing `/api/telemetry` endpoints.
- **Model Disclaimers:** Labeled as *“Prototype XGBoost model”* and *“SWMM / drainage simulation layer — prototype”*.
