import sqlite3
import pandas as pd

conn = sqlite3.connect("air_quality.db")

queries = {
    "Q1 - SDG 11.6.2: WHO Esigini (25 ug/m3) Asan En Kirli 10 Ilce": """
        SELECT d.name AS district_name,
               d.population,
               ROUND(AVG(m.pm25), 2) AS avg_pm25,
               ROUND(AVG(m.pm10), 2) AS avg_pm10
        FROM DISTRICT d
        JOIN MONITORING_STATION s ON d.district_id = s.district_id
        JOIN AIR_QUALITY_MEASUREMENT m ON s.station_id = m.station_id
        GROUP BY d.district_id
        HAVING AVG(m.pm25) > 25
        ORDER BY avg_pm25 DESC
        LIMIT 10;
    """,

    "Q2 - Hassas Bolge Turlerine (Okul/Hastane/Park) Gore Kritik Uyari Sayilari": """
        SELECT sz.zone_type,
               COUNT(a.alert_id) AS total_alerts,
               SUM(CASE WHEN a.severity = 'Critical' THEN 1 ELSE 0 END) AS critical_alerts
        FROM SENSITIVE_ZONE sz
        JOIN ALERT a ON sz.zone_id = a.zone_id
        GROUP BY sz.zone_type
        ORDER BY critical_alerts DESC;
    """,

    "Q3 - Aktif/Yukselmis Uyarisi Olan Ilcelerdeki Hassas Grup Kullanicilari": """
        SELECT u.full_name, u.email, d.name AS district_name,
               a.pollutant_type, a.severity, a.status
        FROM USER u
        JOIN DISTRICT d ON u.district_id = d.district_id
        JOIN MONITORING_STATION s ON d.district_id = s.district_id
        JOIN ALERT a ON s.station_id = a.station_id
        WHERE u.is_vulnerable_group = 1 AND a.status IN ('Active', 'Escalated')
        LIMIT 10;
    """,

    "Q4 - Istasyonlarin Calisma Durumuna Gore Dagilimi (Sistem Yoneticisi)": """
        SELECT status, COUNT(station_id) AS station_count
        FROM MONITORING_STATION
        GROUP BY status;
    """,

    "Q5 - Gercek OpenAQ (Kadikoy) vs. Tum Ag AQI Seviyeleri Karsilastirmasi": """
        SELECT CASE WHEN s.station_id = 999 THEN 'Real OpenAQ (Kadikoy)' ELSE 'Simulated Network' END AS data_source,
               m.aqi_level,
               COUNT(*) AS measurement_count,
               ROUND(AVG(m.pm25), 2) AS mean_pm25,
               ROUND(AVG(m.pm10), 2) AS mean_pm10
        FROM AIR_QUALITY_MEASUREMENT m
        JOIN MONITORING_STATION s ON m.station_id = s.station_id
        GROUP BY data_source, m.aqi_level
        ORDER BY data_source, mean_pm25 DESC;
    """
}

for title, sql in queries.items():
    print(f"\n=== {title} ===")
    df = pd.read_sql_query(sql, conn)
    print(df.to_string(index=False))

conn.close()