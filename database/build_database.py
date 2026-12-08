import sqlite3
import random
from datetime import datetime, timedelta

random.seed(42)

conn = sqlite3.connect("air_quality.db")
cur = conn.cursor()

# 1. TABLOLARI OLUSTUR
cur.executescript("""
DROP TABLE IF EXISTS ALERT;
DROP TABLE IF EXISTS AIR_QUALITY_MEASUREMENT;
DROP TABLE IF EXISTS USER;
DROP TABLE IF EXISTS SENSITIVE_ZONE;
DROP TABLE IF EXISTS MONITORING_STATION;
DROP TABLE IF EXISTS DISTRICT;

CREATE TABLE DISTRICT (
    district_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    population INTEGER NOT NULL,
    area_km2 REAL NOT NULL
);

CREATE TABLE MONITORING_STATION (
    station_id INTEGER PRIMARY KEY,
    district_id INTEGER NOT NULL,
    station_name TEXT NOT NULL,
    latitude REAL NOT NULL,
    longitude REAL NOT NULL,
    status TEXT NOT NULL,
    installed_date TEXT NOT NULL,
    FOREIGN KEY (district_id) REFERENCES DISTRICT(district_id)
);

CREATE TABLE AIR_QUALITY_MEASUREMENT (
    measurement_id INTEGER PRIMARY KEY,
    station_id INTEGER NOT NULL,
    measured_at TEXT NOT NULL,
    pm25 REAL NOT NULL,
    pm10 REAL NOT NULL,
    no2 REAL NOT NULL,
    aqi_level TEXT NOT NULL,
    FOREIGN KEY (station_id) REFERENCES MONITORING_STATION(station_id)
);

CREATE TABLE SENSITIVE_ZONE (
    zone_id INTEGER PRIMARY KEY,
    district_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    zone_type TEXT NOT NULL,
    latitude REAL NOT NULL,
    longitude REAL NOT NULL,
    FOREIGN KEY (district_id) REFERENCES DISTRICT(district_id)
);

CREATE TABLE ALERT (
    alert_id INTEGER PRIMARY KEY,
    station_id INTEGER NOT NULL,
    zone_id INTEGER NOT NULL,
    pollutant_type TEXT NOT NULL,
    severity TEXT NOT NULL,
    status TEXT NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY (station_id) REFERENCES MONITORING_STATION(station_id),
    FOREIGN KEY (zone_id) REFERENCES SENSITIVE_ZONE(zone_id)
);

CREATE TABLE USER (
    user_id INTEGER PRIMARY KEY,
    district_id INTEGER NOT NULL,
    full_name TEXT NOT NULL,
    email TEXT NOT NULL,
    role TEXT NOT NULL,
    is_vulnerable_group INTEGER NOT NULL,
    FOREIGN KEY (district_id) REFERENCES DISTRICT(district_id)
);
""")

ROW_COUNT = 250

# 2. DISTRICT (250 Istanbul sektor kaydi)
base_districts = [
    "Kadikoy", "Uskudar", "Besiktas", "Atasehir", "Maltepe",
    "Sisli", "Bakirkoy", "Fatih", "Beyoglu", "Kartal"
]
for i in range(1, ROW_COUNT + 1):
    name = f"{random.choice(base_districts)}_Sector_{i}"
    pop = random.randint(15000, 120000)
    area = round(random.uniform(2.5, 45.0), 2)
    cur.execute("INSERT INTO DISTRICT VALUES (?, ?, ?, ?)", (i, name, pop, area))

# 3. MONITORING_STATION (250 kayit - Istanbul koordinatlari)
statuses = ["Active", "Active", "Active", "Maintenance", "Faulty"]
for i in range(1, ROW_COUNT + 1):
    d_id = random.randint(1, ROW_COUNT)
    s_name = f"IST_AQ_Station_{i:03d}"
    lat = round(random.uniform(40.90, 41.12), 5)
    lon = round(random.uniform(28.80, 29.25), 5)
    status = random.choice(statuses)
    inst_date = (datetime(2020, 1, 1) + timedelta(days=random.randint(0, 1800))).strftime("%Y-%m-%d")
    cur.execute("INSERT INTO MONITORING_STATION VALUES (?, ?, ?, ?, ?, ?, ?)",
                (i, d_id, s_name, lat, lon, status, inst_date))

# 4. AIR_QUALITY_MEASUREMENT (500 kayit)
for i in range(1, 501):
    s_id = random.randint(1, ROW_COUNT)
    m_time = (datetime(2026, 1, 1) + timedelta(hours=random.randint(0, 8000))).strftime("%Y-%m-%d %H:%M:%S")
    pm25 = round(random.uniform(5.0, 85.0), 2)
    pm10 = round(pm25 * random.uniform(1.2, 2.0), 2)
    no2 = round(random.uniform(10.0, 120.0), 2)
    if pm25 <= 15:
        aqi = "Good"
    elif pm25 <= 25:
        aqi = "Moderate"
    elif pm25 <= 50:
        aqi = "Unhealthy"
    else:
        aqi = "Hazardous"
    cur.execute("INSERT INTO AIR_QUALITY_MEASUREMENT VALUES (?, ?, ?, ?, ?, ?, ?)",
                (i, s_id, m_time, pm25, pm10, no2, aqi))

# 5. SENSITIVE_ZONE (250 kayit - Istanbul koordinatlari)
z_types = ["School", "Hospital", "Park", "Elderly Care Center"]
for i in range(1, ROW_COUNT + 1):
    d_id = random.randint(1, ROW_COUNT)
    z_type = random.choice(z_types)
    z_name = f"{z_type}_{i:03d}"
    lat = round(random.uniform(40.90, 41.12), 5)
    lon = round(random.uniform(28.80, 29.25), 5)
    cur.execute("INSERT INTO SENSITIVE_ZONE VALUES (?, ?, ?, ?, ?, ?)",
                (i, d_id, z_name, z_type, lat, lon))

# 6. ALERT (250 kayit)
pollutants = ["PM2.5", "PM10", "NO2"]
severities = ["Moderate", "High", "Critical"]
alert_statuses = ["Created", "Active", "Escalated", "Resolved"]
for i in range(1, ROW_COUNT + 1):
    s_id = random.randint(1, ROW_COUNT)
    z_id = random.randint(1, ROW_COUNT)
    pol = random.choice(pollutants)
    sev = random.choice(severities)
    st = random.choice(alert_statuses)
    c_at = (datetime(2026, 1, 1) + timedelta(hours=random.randint(0, 8000))).strftime("%Y-%m-%d %H:%M:%S")
    cur.execute("INSERT INTO ALERT VALUES (?, ?, ?, ?, ?, ?, ?)",
                (i, s_id, z_id, pol, sev, st, c_at))

# 7. USER (250 kayit)
roles = ["Citizen", "Citizen", "Citizen", "Urban Planner", "System Admin"]
for i in range(1, ROW_COUNT + 1):
    d_id = random.randint(1, ROW_COUNT)
    f_name = f"User_{i:03d}"
    email = f"user{i:03d}@example.com"
    role = random.choice(roles)
    vuln = 1 if (role == "Citizen" and random.random() < 0.35) else 0
    cur.execute("INSERT INTO USER VALUES (?, ?, ?, ?, ?, ?)",
                (i, d_id, f_name, email, role, vuln))

conn.commit()
conn.close()
print("Veritabani basariyla olusturuldu: air_quality.db")