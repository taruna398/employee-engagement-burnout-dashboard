# Employee Engagement, Satisfaction, and Burnout Diagnostic Analysis

Data Analyst Internship Project — Unified Mentor
Company: Palo Alto Networks (case study)

# About This Project

This project analyzes employee data to spot engagement and burnout warning
signs before employees decide to leave. Instead of only studying attrition
after it happens, this project builds early-warning scores using data that's
already available in HR systems.

Both the project topic and the dataset were provided as part of the
internship.

# What's Included

-  app.py — Streamlit dashboard (interactive web app)
- `data_processing.py` — cleans the data and calculates all key metrics
- `Palo_Alto_Networks.csv` — the dataset (1,470 employees, 31 columns)
- `requirements.txt` — Python packages needed to run this project

# Key Metrics Built

- **Engagement Index** — a 0–100 score combining JobInvolvement, JobSatisfaction,
  EnvironmentSatisfaction, and RelationshipSatisfaction
- **Burnout Risk Level** — Low / Medium / High, based on overtime and work-life balance
- **Burnout Risk Score** — a 0–100 number version of burnout risk

# Dashboard Features

The dashboard has 4 tabs:
1. **Engagement Health Overview** — overall scores and distributions
2. **Burnout Risk Dashboard** — who's at risk and why
3. **Role & Career Stage Analysis** — engagement by job role and tenure
4. **Manager Action Panel** — low-engagement alerts and priority areas

Filters available: Department, Job Role, Overtime, Engagement threshold, Years at Company

# How to Run This Project

 1. Install the required packages
 2. Run the dashboard
 3. It will open automatically in your browser at `localhost:8501`

# Key Findings

- Average company-wide engagement score: 57.4 / 100
- Burnout risk is concentrated in Research & Development, especially
  Laboratory Technicians
- Employees with the lowest engagement scores left the company at 42%,
  compared to just 11% for the highest engagement group — confirming these
  Scores actually relate to real attrition

# Deliverables

- Streamlit Dashboard (this repository)
- Research Paper (full analysis and findings)
- Executive Summary (short overview for leadership)
