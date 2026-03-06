# Dynamic Pricing Engine for E-Commerce

## Project Overview
This project implements a **Dynamic Pricing Engine** that analyzes sales data, competitor pricing, and promotions to recommend optimal prices. The system uses statistical modeling and machine learning to forecast demand and maximize revenue.

## Objectives
- Analyze pricing and sales trends
- Estimate **price elasticity of demand**
- Forecast demand using machine learning
- Build a **price optimization engine**
- Provide an **interactive dashboard** for scenario simulation

## Technologies Used
- Python  
- Pandas  
- NumPy  
- Matplotlib  
- Seaborn  
- Scikit-learn  
- Statsmodels  
- Streamlit  

## Dataset Description

### Sales Data
Includes product price and units sold over time.

### Competitor Pricing
Contains competitor price information.

### Promotion Data
Indicates whether promotions were active.


## Methodology

### 1 Data Ingestion and Preparation
Multiple datasets were merged and cleaned to create a unified analysis dataset.

### 2 Exploratory Data Analysis
Visualizations were created to understand sales trends and the relationship between price and demand.

### 3 Feature Engineering
New features such as **price gap, rolling sales, and promotion interaction** were created.

### 4 Price Elasticity Modeling
A **log-log regression model** was used to estimate how price changes impact demand.

### 5 Demand Forecasting
A **Random Forest model** was trained to predict demand using pricing and seasonal features.

### 6 Price Optimization
Multiple price points were simulated to identify the price that maximizes revenue.

### 7 Feature Importance Analysis
Feature importance was analyzed to determine which variables most influence demand.


## Interactive Dashboard
A **Streamlit dashboard** allows users to simulate pricing scenarios by adjusting:

- Product price  
- Competitor price  
- Promotion status  

The dashboard displays predicted demand and estimated revenue.

## Project Structure
```bash
dynamic_pricing_project
│
├── dashboards
│   └── app.py
│
├── data
│   ├── sales_data.csv
│   ├── competitor_prices.csv
│   └── promotions.csv
│
├── exports
│   └── feature_importance.png
│
├── notebooks
│   └── pricing_analysis.ipynb
│
├── reports
│   └── executive_summary.txt
│
├── requirements.txt
└── README.md
```

## How to Run the Project

### Install Dependencies
```bash
pip install -r requirements.txt
```
### Run Notebook
Open and run:
```bash
notebooks/pricing_analysis.ipynb
```
### Launch Dashboard
```bash
streamlit run dashboards/app.py
```

## Results
The model identifies an **optimal price around 130**, producing the highest projected revenue.

## Business Impact
The system helps businesses evaluate pricing strategies and improve revenue through data-driven decisions.
