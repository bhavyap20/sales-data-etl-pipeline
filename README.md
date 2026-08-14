# Sales Data ETL & Business Intelligence Pipeline

## Project Overview

An end-to-end Sales Data ETL and Business Intelligence project that transforms raw sales data into a clean, validated, analysis-ready dataset and loads it into MySQL for business analysis and Power BI reporting.

## Project Objectives

- Build an end-to-end ETL pipeline using Python.
- Clean, transform, and validate raw sales data.
- Load processed data into a MySQL database.
- Perform business analysis using SQL.
- Build an interactive Power BI dashboard for business insights.

## Tech Stack

- Python
- Pandas
- NumPy
- MySQL
- SQL
- Power BI
- Git & GitHub

## ETL Workflow

Raw Sales Data
→ Extract
→ Transform
→ Validate
→ Load into MySQL
→ SQL Analysis
→ Power BI Dashboard

## Project Structure

```text
sales-data-etl-pipeline/
│
├── data/
│   ├── raw/
│   └── processed/
│
├──powerBI/
│    ├── Project Dashboard.pbix
│    └── dashboard.png
│
├── sql/
│   └── sales_analysis.sql
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   └── load.py
│
└── README.md