# Enterprise Operational Analytics & Agentic Quality Control Platform

An end-to-end operational analytics, data pipeline, and AI-enabled exception handling platform designed for enterprise decision-making, inventory tracking, and process automation.

## 📌 Features & Architecture
- **Linux Environment:** Built and deployed in Ubuntu using Python virtual environments (`venv`).
- **Data Modeling & SQL:** Star schema design (`dim_suppliers`, `dim_products`, `fact_operational_orders`) and window-function views for anomaly detection.
- **Distributed Processing:** PySpark data transformations calculating stock metrics, pricing variances, and supplier performance summaries.
- **Automated Testing:** `pytest` data quality assertions verifying schema integrity and primary key rules.
- **Agentic AI Solutions:** Python-based operational agent with tool-calling execution to diagnose supply anomalies and recommend action plans.
- **Reporting & Visualization:** Interactive Streamlit operational dashboard showcasing real-time KPIs and AI action logs.
- **Orchestration:** Airflow DAG task flow structure for daily automated execution.

## 🚀 How to Run Locally in Ubuntu

### 1. Activate Environment & Install Dependencies
```bash
source venv/bin/activate
pip install -r requirements.txt
