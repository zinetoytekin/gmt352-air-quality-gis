# Urban Air Quality Monitoring and Early Warning System
**Course:** GMT 352 – Geographical Information Systems (Final Project)  
**Institution:** Hacettepe University, Department of Geomatics Engineering  
**Instructor:** Dr. Berk Anbaroğlu  

---

## 1. Problem Definition
Rapid urbanization and increasing vehicular and industrial emissions have made air pollution a critical public health and environmental challenge in metropolitan areas. Existing air quality monitoring networks often provide raw, fragmented data without spatial context, making it difficult for citizens—especially vulnerable groups (children, elderly, respiratory patients)—to assess localized risks near sensitive zones such as schools and hospitals.

This project designs a geospatial engineering system that integrates real-time/historical air quality measurements with urban spatial data to monitor pollutant levels (PM2.5, PM10, NO2), detect threshold exceedances, and issue location-based early warnings.

---

## 2. UN Sustainable Development Goals (SDG) Linkage
This system directly supports **SDG 11 (Sustainable Cities and Communities)** and **SDG 3 (Good Health and Well-being)**:
* **SDG Indicator 11.6.2:** *Annual mean levels of fine particulate matter (e.g., PM2.5 and PM10) in cities (population weighted).*
* **SDG Target 3.9:** *Substantially reduce the number of deaths and illnesses from hazardous chemicals and air, water, and soil pollution.*

**Contribution to Measuring Indicators:**  
The relational spatial database continuously aggregates station-level PM2.5 and PM10 readings over time and links them to urban districts and population-dense sensitive zones. Through spatial and temporal SQL queries, the system automatically computes population-weighted monthly/annual mean pollutant concentrations and identifies regions exceeding World Health Organization (WHO) air quality guidelines.

---

## 3. Literature Review (Scopus Paper Integration)
* **Reference:** *Localizing SDG 11.6.2 via Earth Observation, Modelling and Spatial Analysis*, Remote Sensing, 15(4), 1082 (2023).
* **Scopus Record:** [View on Scopus](https://www.scopus.com/pages/publications/85149239691?origin=resultslist)
* **Summary of Findings:** The study emphasizes that accurately measuring UN SDG Indicator 11.6.2 requires combining annual mean PM2.5 concentrations with localized urban population data rather than relying solely on national averages. It highlights that intra-urban pollution gradients vary significantly across city districts, and benchmarking local concentrations against WHO Air Quality Guidelines (AQG) and EU limit values (e.g., 25 µg/m³) is essential for actionable urban planning.
* **How Findings Were Utilized in Our Design:**
  1. **Population-Weighted Spatial Schema:** Directly inspired by the paper's SDG 11.6.2 methodology, our `DISTRICT` entity stores `population` and `area_km2` alongside `MONITORING_STATION` readings, enabling SQL queries that compute population-weighted PM2.5 averages per district.
  2. **Threshold-Based Early Warnings:** The WHO and EU limit values discussed in the paper were adopted as the trigger thresholds in our `ALERT` entity to classify pollution severity and notify vulnerable groups near `SENSITIVE_ZONE` locations.

---

## 4. Legal and Ethical Aspects
* **Data Privacy (KVKK / GDPR):** Citizens subscribing to location-based alerts share personal contact details and spatial coordinates. The system collects only minimal necessary data, anonymizes user locations in analytical queries, and requires explicit consent.
* **Regulatory Compliance & Open Data:** Air quality thresholds align with national environmental regulations (*Hava Kalitesi Değerlendirme ve Yönetimi Yönetmeliği*) and WHO standards. External datasets (e.g., OpenAQ, OpenStreetMap) are used in compliance with their respective open-data licenses (ODbL, CC-BY).
* **Ethical Principles:**
  * *Transparency & Reliability:* Sensor calibration status and data timestamps are visible to prevent public panic caused by false alarms or faulty sensors.
  * *Environmental Justice:* Monitoring and alert prioritization cover all urban districts equitably, ensuring low-income or high-density areas near industrial zones are not underrepresented.

---

## 5. Mini-World, Stakeholders, and Requirements
### Mini-World
The system models an urban metropolitan area divided into **Districts** containing fixed **Monitoring Stations** that record periodic **Air Quality Measurements** (PM2.5, PM10, NO2, timestamp). The city also contains **Sensitive Zones** (schools, hospitals, parks) with defined spatial locations. When pollutant levels exceed predefined thresholds, the system generates **Alerts** targeted at **Users** subscribed to the affected districts.

### Stakeholders (Actors)
1. **Citizens / Vulnerable Groups:** View local air quality levels, subscribe to specific districts, and receive early warning alerts (with priority health advice for vulnerable groups).
2. **Urban Planners / Municipal Environmental Officers:** Analyze spatial-temporal pollution trends, monitor SDG 11.6.2 compliance, and plan mitigation actions.
3. **System Administrator:** Manages monitoring station records, updates pollutant thresholds, maintains database integrity, and monitors sensor health.
4. **Monitoring Stations (External System/Sensors):** Periodically transmit timestamped pollutant measurements to the database.

### Functional Requirements
* **FR-1:** The system shall store and manage spatial locations and operational statuses of air quality monitoring stations.
* **FR-2:** The system shall record periodic pollutant measurements (PM2.5, PM10, NO2) linked to each station.
* **FR-3:** The system shall automatically generate an alert when a measurement exceeds WHO or national threshold limits.
* **FR-4:** Users shall be able to query current air quality near sensitive zones and receive notifications for their subscribed districts.
* **FR-5:** Urban planners shall be able to generate aggregated statistical reports (e.g., population-weighted annual mean PM2.5 per district) to track SDG 11.6.2.

---

## 6. System Design & Diagrams
All architectural and UML diagrams are stored in the `diagrams/` directory:
* **Entity-Relationship (ER) Diagram:** `diagrams/er_diagram.png` (6 entities: `DISTRICT`, `MONITORING_STATION`, `AIR_QUALITY_MEASUREMENT`, `SENSITIVE_ZONE`, `ALERT`, `USER`)
* **Use-Case Diagram:** `diagrams/use_case_diagram.png`
* **State-Machine Diagram:** `diagrams/state_machine_diagram.png`
* **Sequence Diagram:** `diagrams/sequence_diagram.png`

---

## 7. Repository Structure
```text
├── README.md
├── diagrams/       # ER, Use-Case, State-Machine, and Sequence diagrams
├── database/       # SQL schema, real-life + artificial datasets (200+ rows/table), and queries
└── report/         # Final project report (max 10 pages)