# NIFTY100 Financial Intelligence System

A financial analytics and business intelligence project developed during a mentor-guided Data Analyst internship at Bluestock Fintech (April–May 2026).

## Overview
The system helps analysts explore company financial statements, compare performance and retrieve composite financial health scores.

## Analytics workflow
- Clean and standardise profit and loss, balance sheet and cash flow data using Python, pandas and NumPy.
- Transform financial data into a PostgreSQL star-schema warehouse.
- Derive financial ratios and validate metrics using SQL.
- Evaluate weighted health scores and peer similarity.
- Present financial insights through Power BI and a Django web application.

## Financial health scoring
| Component | Weight |
|---|---:|
| Profitability | 25% |
| Growth | 20% |
| Debt management | 20% |
| Cash flow strength | 15% |
| Dividend quality | 10% |
| Trend analysis | 10% |

## Business intelligence
The internship report documents six Power BI dashboards: Company Overview, Sector Comparison, Growth Analytics, Debt Monitor, Dividend Analysis and Health Leaderboard. DAX measures and dashboard figures were cross-checked against warehouse queries.

## Repository contents
- `api/models.py`: mappings to company, profit and loss, and health score tables.
- `api/views.py`: SQL-backed REST views for company listings, up to five years of financial data and health scores.
- `niftywebsite/`: Django project configuration.
- `templates/` and `api/templates/`: web interface templates.

## Technology stack
Python, Django REST Framework, PostgreSQL, SQL, pandas, NumPy, scikit-learn, Power BI and DAX.

## Running locally
Create a Python virtual environment, install Django, Django REST Framework and a PostgreSQL driver, and configure the database connection locally. The application expects an existing warehouse with compatible tables. Run `python manage.py runserver` after configuration.

## Scope and limitations
This repository contains the web application and API layer. The original warehouse data, ETL notebooks, scoring implementation and Power BI PBIX file are not included, so the full analytics pipeline cannot be reproduced from this repository alone. The analytics workflow above is documented in the internship report. No credentials or private data should be committed.

## Author
Shre Harini AK — internship project contributions within a mentor-guided team.
