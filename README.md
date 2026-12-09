# Airline Delays Analysis Dashboard

## Project Overview
This project analyzes airline flight delays using Python and Power BI. It explores delay patterns across airlines, airports, years, months, and different delay causes.

## Tools and Technologies
- Python
- Pandas
- Power BI
- DAX

## Dataset
The dataset contains airline flight information from 2013 to 2023, with over 171,000 records and 21 columns.

The dataset was cleaned and prepared before being used in Power BI. The original dataset is not included in this repository.

## Data Preparation
- Loaded and inspected the airline dataset using Python and Pandas.
- Removed records with all flight-statistics fields missing.
- Checked missing values, duplicates, and invalid numeric values.
- Exported the cleaned dataset for Power BI analysis.

## Dashboard Features
The Power BI dashboard includes 4 KPI cards and 9 analytical charts.

Key analysis areas:
- Total and delayed flights
- Delay percentage
- Total delay minutes
- Delays by airline and airport
- Yearly and monthly delay trends
- Delay causes
- Flight cancellations and diversions
- Average delay minutes by airline

## Project Files
- `Airline_Delays_Dashboard.pbix` – Power BI dashboard
- `convert_airline_data.py` – Python data conversion script

## Learning Outcomes
- Practiced data cleaning using Python and Pandas.
- Learned to create DAX measures in Power BI.
- Built a multi-visual analytical dashboard.
- Practiced presenting data insights through visualization.

## Author
Created as a beginner Data Analytics portfolio project.
## Dashboard Preview

![Airline Delays Dashboard](./airline-dashboard.jpg)
