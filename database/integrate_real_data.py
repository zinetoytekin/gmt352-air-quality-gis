import sqlite3
import pandas as pd

# 1. Gercek OpenAQ CSV dosyasini oku
df = pd.read_csv("real_openaq_data.csv")

# Saatlik pm25 ve pm10 degerlerini ayni satirda birlestir
pivoted = df.pivot_table(
    index="datetimeLocal",
    columns="parameter",
    values="value",
    aggfunc="mean"
).reset_index()

conn = sqlite3.connect("air_quality.db")
cur = conn.cursor()

# 2. Kadikoy ilcesini (district_id = 999) ve gercek istasyonu (station_id = 999) ekle
cur.execute("""
INSERT OR IGNORE INTO DISTRICT (district_id, name, population, area_km2)
VALUES (999, 'Kadikoy_Caferaga_Real', 485000, 25.09)
""")

cur.execute("""
INSERT OR IGNORE INTO MONITORING_STATION
(station_id, district_id, station_name, latitude, longitude, status, installed_date)
VALUES (999, 999, 'KadikoyB-7 - Mehmet Ayvalitas Parki (Caferaga)', 40.98441, 29.02714, 'Active', '2024-10-03')
""")

# 3. 144 saatlik gercek olcumu AIR_QUALITY_MEASUREMENT tablosuna ekle
cur.execute("SELECT COALESCE(MAX(measurement_id), 0) FROM AIR_QUALITY_MEASUREMENT")
next_id = cur.fetchone()[0] + 1

added = 0
for _, row in pivoted.iterrows():
    dt = str(row["datetimeLocal"]).replace("T", " ")[:19]
    pm25 = round(float(row["pm25"]), 2)
    pm10 = round(float(row["pm10"]), 2)
    no2 = 25.0  # Istasyonda NO2 sensoru olmadigi icin varsayilan referans deger

    if pm25 <= 15:
        aqi = "Good"
    elif pm25 <= 25:
        aqi = "Moderate"
    elif pm25 <= 50:
        aqi = "Unhealthy"
    else:
        aqi = "Hazardous"

    cur.execute("""
        INSERT INTO AIR_QUALITY_MEASUREMENT
        (measurement_id, station_id, measured_at, pm25, pm10, no2, aqi_level)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (next_id, 999, dt, pm25, pm10, no2, aqi))

    next_id += 1
    added += 1

conn.commit()
conn.close()
print(f"Basarili! {added} adet gercek Kadikoy OpenAQ olcumu veritabanina eklendi.")