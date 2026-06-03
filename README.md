# Amsterdam Housing Market — Investment Opportunity Analysis

## Overview
This project analyzes the Amsterdam residential real estate market to identify properties that are priced below the average market value of their neighborhood. The goal is to surface potential investment opportunities using publicly available data, SQL analysis, and Python visualizations.

## Business Question
> Which properties in Amsterdam are currently priced below the average price per m² of their zone, and where are they located?

## Dataset
- **Source:** Kaggle — Amsterdam Housing Prices
- **Size:** 924 properties (919 after cleaning)
- **Fields:** Address, Zip Code, Price, Area (m²), Rooms, Latitude, Longitude

## Tools Used
- **Python** — data loading, cleaning, and visualization (pandas, matplotlib, folium)
- **SQL / SQLite** — data analysis and opportunity detection
- **Excel** — reporting and charts

## Project Structure



# Amsterdam Housing Market — Investment Opportunity Analysis

## Overview
This project analyzes the Amsterdam residential real estate market to identify properties that are priced below the average market value of their neighborhood. The goal is to surface potential investment opportunities using publicly available data, SQL analysis, and Python visualizations.

## Business Question
> Which properties in Amsterdam are currently priced below the average price per m² of their zone, and where are they located?

## Dataset
- **Source:** Kaggle — Amsterdam Housing Prices
- **Size:** 924 properties (919 after cleaning)
- **Fields:** Address, Zip Code, Price, Area (m²), Rooms, Latitude, Longitude

## Tools Used
- **Python** — data loading, cleaning, and visualization (pandas, matplotlib, folium)
- **SQL / SQLite** — data analysis and opportunity detection
- **Excel** — reporting and charts

## Project Structure

```
amsterdam_housing_project/
│
├── amsterdam_housing.csv       # Raw dataset
├── amsterdam_housing.db        # SQLite database
├── setup.py                    # Loads CSV into SQLite
├── analizar.py                 # Detects investment opportunities
├── exportar.py                 # Exports results to Excel
├── visualizar.py               # Generates price charts
├── mapa.py                     # Generates interactive map
├── consultas.sql               # SQL queries
├── analisis_zonas.xlsx         # Zone analysis export
├── oportunidades.xlsx          # Opportunity properties export
└── mapa_oportunidades.html     # Interactive map of Amsterdam
```


## Analysis Steps

### 1. Data Cleaning
Removed 5 duplicate entries and filtered properties outside Amsterdam boundaries using coordinate filters.

### 2. Zone Analysis
Grouped properties by the first 4 digits of their zip code to define neighborhood zones. Calculated average price, average price per m², minimum and maximum prices per zone across 58 zones with more than 5 properties.

### 3. Opportunity Detection
Identified properties where the price per m² is below the average for their zone. Calculated the percentage discount relative to the zone average (`Diferencia_pct`).

### 4. Visualization
- Bar charts comparing price per m² and average price across the top 15 zones
- Interactive map showing all opportunity properties with full details on click

## Key Findings
- The most expensive zones (1071, 1075, 1017) are located in the historic canal belt and Oud-Zuid, with prices exceeding €9,000/m²
- The gap between the most and least expensive zones is nearly 4x
- High average price does not always mean high price per m² — larger properties in expensive zones can offer better value per square meter
- 19 properties were identified as priced below their zone average, concentrated in central areas with some dispersion toward the west and southeast

## Next Steps
- Enrich the dataset with more recent listings via web scraping
- Add time-series analysis to detect price trends by zone
- Build an automated alert system for new below-market listings
- Deploy as an interactive dashboard using Power BI or Tableau Public