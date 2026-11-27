"""
Urban Flood Nowcast - SQLite Database Layer
Stores real-time sensor streams, historical flood archives, drainage infrastructure, and emergency alerts.
"""

import sqlite3
import csv
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "urban_flood.db")
CSV_PATH = os.path.join(os.path.dirname(__file__), "flood_data.csv")

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    conn = get_db_connection()
    cursor = conn.cursor()

    # 1. Historical Flood Records Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS historical_floods (
        id INTEGER PRIMARY KEY,
        date TEXT,
        event TEXT,
        rainfall_mm_hr REAL,
        water_level_cm REAL,
        elevation_m REAL,
        drainage_capacity_mm_hr REAL,
        historical_flood INTEGER,
        peak_depth_cm REAL,
        flood_occurred INTEGER,
        affected_zone TEXT
    )
    """)

    # 2. Live Sensor Telemetry Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sensor_telemetry (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        sensor_id TEXT,
        rainfall_mm_hr REAL,
        water_level_cm REAL,
        drainage_load_pct REAL,
        flood_risk TEXT
    )
    """)

    # 3. Drainage Infrastructure Nodes Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS drainage_nodes (
        id TEXT PRIMARY KEY,
        name TEXT,
        node_type TEXT,
        latitude REAL,
        longitude REAL,
        capacity_mm_hr REAL,
        current_flow REAL,
        surcharge_pct REAL,
        overflow_status TEXT
    )
    """)

    # 4. Emergency Alerts Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS emergency_alerts (
        id TEXT PRIMARY KEY,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        target_road TEXT,
        risk_level TEXT,
        expected_depth_cm REAL,
        predicted_in_min INTEGER,
        status TEXT
    )
    """)

    conn.commit()

    # Seed historical records from flood_data.csv if table is empty
    cursor.execute("SELECT COUNT(*) FROM historical_floods")
    count = cursor.fetchone()[0]
    if count == 0 and os.path.exists(CSV_PATH):
        with open(CSV_PATH, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                cursor.execute("""
                INSERT INTO historical_floods (
                    id, date, event, rainfall_mm_hr, water_level_cm, elevation_m,
                    drainage_capacity_mm_hr, historical_flood, peak_depth_cm, flood_occurred, affected_zone
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    int(row["id"]),
                    row["date"],
                    row["event"],
                    float(row["rainfall_mm_hr"]),
                    float(row["water_level_cm"]),
                    float(row["elevation_m"]),
                    float(row["drainage_capacity_mm_hr"]),
                    int(row["historical_flood"]),
                    float(row["peak_depth_cm"]),
                    int(row["flood_occurred"]),
                    row["affected_zone"],
                ))
        conn.commit()
        print(f"[DB] Initialized SQLite database with seed records from {CSV_PATH}")

    conn.close()

if __name__ == "__main__":
    init_database()
