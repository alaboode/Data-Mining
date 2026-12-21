# Real-Time Predictive Policing and Crime Pattern Mining System for Jordanian Urban Centers

## Project Overview

This project aims to develop a data mining framework for analyzing crime patterns and predicting crime categories in Jordanian urban centers.

The project focuses on four major cities:
- Amman
- Irbid
- Zarqa
- Mafraq

The system uses data mining and machine learning techniques to identify crime patterns, detect geographical hotspots, and discover relationships between crime categories and contextual factors.

## Project Objectives

The main objectives are:

1. Analyze historical crime data in Jordan.
2. Identify high-density crime areas using clustering techniques.
3. Predict crime categories using machine learning algorithms.
4. Discover relationships between crime patterns and contextual factors.
5. Develop an interactive dashboard for data visualization and analysis.

## Data Mining Techniques

### 1. Clustering
- DBSCAN

Used to identify geographical crime hotspots based on spatial density.

### 2. Classification
- Random Forest
- XGBoost
- LightGBM

Used to classify and predict crime categories.

### 3. Association Rule Mining
- FP-Growth

Used to discover relationships between contextual factors and crime categories.

## Dataset Sources

The project plans to collect and integrate data from the following sources:

- Public Security Directorate (PSD), Jordan.
- Jordan Open Government Data Portal.
- UNODC Data Portal.
- World Bank Open Data.
- Department of Statistics (DoS).
- Ministry of Justice reports.
- Weather data sources.

All datasets will be evaluated for availability, reliability, and suitability before being included in the analysis.

## Data Preprocessing

The preprocessing stage includes:

- Data Cleaning.
- Handling Missing Values.
- Feature Engineering.
- Categorical Encoding.
- Data Scaling.
- Feature Selection.

## Technologies and Tools

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- LightGBM
- MLxtend
- Matplotlib
- Seaborn
- Jupyter Notebook
- Streamlit
- Folium
- Plotly

## Project Structure

```text
Data-Mining/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── src/
│
├── dashboard/
│
├── reports/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Expected Outcomes

1. A cleaned and structured crime dataset.
2. Crime hotspot detection and visualization.
3. Machine learning classification results.
4. Association rules and discovered patterns.
5. An interactive Streamlit dashboard.
6. A final project report documenting the methodology and results.

## Project Team

- Yakut J. Jacob
- Abdullah Mohammed Mahmoud
- Bashar Mohammed Saleem
- Qais Belal Ahmed
- Hamzah Daher Mustafa

## Academic Information

**University:** Al al-Bayt University

**Faculty:** Prince Al Hussein bin Abdullah II Faculty of Information Technology

**Department:** Information Systems

**Course:** Data Mining (902432)

**Project Supervisor:** Dr. AlaaDdin Al-Shidaifat

## Live Dashboard
Open the interactive dashboard here: [Jordan Crime Analysis Dashboard](https://data-mining-jlwgua3spykht6ywrdy9ke.streamlit.app/)

## How to Run Locally
```bash
git clone [https://github.com/alaboode/Data-Mining.git](https://github.com/alaboode/Data-Mining.git)
cd Data-Mining
pip install -r requirements.txt
streamlit run dashboard/app.py
```
## Dataset Source

The dataset used in this project is documented in:

[Data Source Documentation](Data/SOURCE.md)

The original data publisher and source document are identified
in the source documentation.

