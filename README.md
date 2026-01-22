SMART CITY POLLUTION ANALYTICS DASHBOARD

PROJECT OVERVIEW
This project demonstrates an end-to-end data engineering and analytics pipeline focused on urban air pollution monitoring.
It ingests real-world air quality data, processes it through structured ETL layers, stores curated analytical datasets,
and presents insights using an interactive Power BI dashboard.

The objective is to showcase production-style data workflows rather than toy examples.

ARCHITECTURE OVERVIEW

API (Air Quality Data)
        |
        v
Python Ingestion
        |
        v
Raw Data (JSON)
        |
        v
Cleaning & Validation
        |
        v
Clean Data (CSV)
        |
        v
Aggregation
        |
        v
Curated Data (Daily Metrics)
        |
        v
SQLite (Analytics)
        |
        v
Power BI Dashboard

TECH STACK
- Python for data ingestion and ETL
- Pandas for data cleaning and transformations
- SQLite for analytical data storage
- SQL for querying and analysis
- Power BI for interactive dashboards
- VS Code as the development environment

PROJECT STRUCTURE

smart-city-traffic-pollution/
|
|-- ingestion/
|   |-- pollution_ingest.py
|
|-- etl/
|   |-- pollution_clean.py
|   |-- pollution_curated.py
|
|-- data/
|   |-- raw/
|   |-- clean/
|   |-- curated/
|
|-- database/
|   |-- pollution.db
|
|-- sql/
|   |-- load_pollution_to_sqlite.py
|   |-- run_pollution_queries.py
|
|-- dashboards/
|   |-- Smart_City_Pollution_Dashboard.pbix
|
|-- README.md

DATA PIPELINE

1. Ingestion
Air quality data (PM2.5) is fetched from a public API.
Raw responses are stored as timestamped JSON files.

2. Cleaning
Null values are removed.
Timestamps are standardized.
Relevant pollution metrics are extracted.

3. Curation
Daily average PM2.5 values are calculated.
Curated datasets are saved as CSV files for analytics.

4. Analytics
Curated data is loaded into SQLite.
SQL queries are used to analyze trends and pollution extremes.

POWER BI DASHBOARD

The dashboard includes:
- A daily PM2.5 trend line showing pollution variation over time
- A KPI card displaying the overall average PM2.5 for the selected date range
- A table highlighting the most polluted days
- A date range slicer enabling interactive time-based filtering

All visuals use correct aggregations and respond dynamically to filters.

KEY HIGHLIGHTS
- Built a complete raw to clean to curated data pipeline
- Handled real-world analytics issues such as incorrect default aggregations
  and date hierarchy pitfalls in Power BI
- Designed an analytics-ready data model
- Delivered a recruiter-ready interactive dashboard

FUTURE ENHANCEMENTS
- Integrate traffic volume data to analyze correlation with pollution
- Automate ingestion scheduling
- Extend the pipeline to cloud platforms such as AWS or Azure
- Publish the dashboard to Power BI Service

AUTHOR
Adit Ghanekar
Data Engineer | Analytics | BI & ML Systems
