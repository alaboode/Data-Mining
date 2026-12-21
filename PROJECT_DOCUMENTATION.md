# Project Documentation

## Real-Time Predictive Policing and Crime Pattern Mining System for Jordanian Urban Centers

**Repository:** https://github.com/alaboode/Data-Mining  
**Course:** Data Mining (902432)  
**Institution:** Al al-Bayt University  
**Primary implementation language:** Python

---

## 1. Project Overview

This project describes a data-mining framework for studying crime patterns in four Jordanian urban centers: **Amman, Irbid, Zarqa, and Mafraq**. Its goal is to combine crime-related and contextual information to explore patterns over time and across locations, identify geographic concentrations, predict crime categories, and discover associations between crime events and contextual factors.

The repository README identifies five main objectives:

1. Analyze historical crime data.
2. Identify high-density crime areas using clustering.
3. Predict crime categories with machine-learning algorithms.
4. Discover relationships between crime patterns and contextual factors.
5. Present analysis through an interactive dashboard.

The project is intended to support analytical understanding and data-informed planning. Model outputs should be interpreted as patterns in the available data, not as proof that a particular person or place will be involved in crime.

## 2. Scope and Study Area

The planned geographic scope is:

- Amman
- Irbid
- Zarqa
- Mafraq

The proposed analysis has three main data-mining tasks:

| Task | Purpose | Planned technique |
|---|---|---|
| Spatial clustering | Find groups of nearby crime records and explore geographic concentrations | DBSCAN |
| Classification | Predict the crime category from relevant features | Random Forest, XGBoost, LightGBM |
| Association-rule mining | Find co-occurring relationships between contextual attributes and crime categories | FP-Growth |

## 3. Data Sources and Provenance

The repository README and project proposal identify the following candidate sources:

| Source | Intended contribution | Provenance information still required for each downloaded dataset |
|---|---|---|
| Public Security Directorate (PSD), Jordan | Official public-safety and crime statistics | Exact report/dataset title, direct URL, publication date, access date, and applicable usage terms |
| Jordan Open Government Data Portal | Government datasets and administrative data | Exact dataset page, publisher, update date, access date, and licence/terms |
| UNODC Data Portal | International crime and justice indicators for context | Exact indicator/table URL, country, years, and definition of each measure |
| World Bank Open Data | Country-level socioeconomic and contextual indicators | Exact indicator codes, country, years, and source metadata |
| Department of Statistics (DoS), Jordan | Official demographic and statistical context | Exact table/report, reporting period, and publication details |
| Ministry of Justice reports | Justice-sector statistics and contextual information | Exact report title, page/table, publication date, and URL |
| Weather data source/API | Daily environmental variables such as temperature, precipitation, and humidity | Provider, endpoint/dataset, location coverage, units, dates, access date, and terms |

### Important data-source rule

The repository currently lists these sources as sources the project **plans to collect and integrate**. The README does not identify the exact downloaded files or provide a direct source URL for every file. Therefore, do not describe every source above as already downloaded or integrated until the corresponding file and source record have been checked.

For every actual dataset placed in `data/raw/`, record:

- Original dataset/report name.
- Publishing organization.
- Direct URL to the exact dataset or report (not just the organization homepage).
- Download/access date.
- Coverage period and geographic coverage.
- Original file name and format.
- Licence or terms of use, when provided.
- Any filtering, extraction, or conversion performed before analysis.

A source register can be maintained in `data/DATA_SOURCES.md` or in a table in the final report.

## 4. Repository Structure

The README documents the following project structure:

```text
Data-Mining/
│
├── data/
│   ├── raw/          # Original downloaded datasets; do not overwrite these
│   └── processed/    # Cleaned and transformed datasets used for analysis
│
├── notebooks/       # Jupyter notebooks for exploration and experiments
├── src/             # Reusable Python source code
├── dashboard/       # Streamlit dashboard application
├── reports/         # Project report and exported analysis outputs
│
├── requirements.txt # Python package dependencies
├── .gitignore       # Files and folders excluded from Git
└── README.md        # Project overview and run instructions
```

The folder names are documented in the repository README. The README does not enumerate every notebook or Python module, so exact file-by-file responsibilities should be added after reviewing the files currently stored in those folders.

## 5. End-to-End Workflow

The following workflow consolidates the steps described in the repository README and the project proposal. It documents the project's methodology; a step should only be marked **completed** after its notebook/script and output have been checked.

### Step 1 — Collect and register the source data

1. Identify the exact official dataset or report required for the analysis.
2. Download or retrieve the original data from its publisher.
3. Preserve an unchanged copy in `data/raw/`.
4. Record the source details in the data-source register.
5. Check the geographic and time coverage before combining sources.
6. Confirm that the fields have compatible meanings and units before integration.

**Output:** Original data files and a provenance record.

### Step 2 — Inspect and understand the data

For each raw file:

1. Load the file with the appropriate Python reader.
2. Inspect the number of records and columns.
3. Review column names and data types.
4. Identify date/time, geographic, numeric, categorical, and text attributes.
5. Calculate missing-value counts and percentages.
6. Check for duplicate records and inconsistent category labels.
7. Check whether coordinates and district/city identifiers are valid.
8. Summarize the time period and geographic coverage.

**Output:** A data-understanding summary describing the schema, quality issues, coverage, and limitations.

### Step 3 — Prepare and clean the data

The proposal identifies these preparation operations:

1. **Cleaning:** inspect invalid and inconsistent records.
2. **Missing values:** assess missingness and decide how to handle it according to the meaning of each field. The selected method should be recorded for each affected column.
3. **Geographic validation:** filter out records without valid coordinates or required district designations when those fields are necessary for spatial analysis.
4. **Consistency:** standardize category labels, date/time representations, and measurement units before joining datasets.
5. **Integration:** combine compatible sources only after checking their schemas, geographic coverage, and time periods.

Do not silently delete records or fill values with arbitrary values. Record the number of records before and after each operation and explain the reason for the change.

**Output:** A documented, cleaned dataset saved under `data/processed/`.

### Step 4 — Feature engineering

The project proposal describes creating features that make the records more useful for analysis, including:

- Grouping timestamps into time windows.
- Creating indicators for weekends and workdays.
- Creating national-holiday indicators where reliable holiday-date data is available.
- Adding or aligning contextual weather attributes, such as temperature, precipitation, and humidity, when the required data is available.
- Preparing location attributes at a consistent city/district level.

The exact derived columns should be listed in the final data dictionary, with a definition for each one.

**Output:** A feature-engineered dataset with documented new columns.

### Step 5 — Encode and scale features

The proposal identifies two preprocessing operations:

- **Categorical encoding:** use One-Hot Encoding or Label Encoding as appropriate to the variable. The choice should reflect whether categories have a meaningful order.
- **Numeric scaling:** apply Min-Max scaling to selected numeric or spatial features when required by the chosen algorithm.

Fit preprocessing transformations using training data only when evaluating predictive models, then apply the fitted transformations to validation/test data. This helps avoid information leakage.

**Output:** Model-ready feature matrices and saved preprocessing definitions where applicable.

### Step 6 — Feature selection

The proposal recommends using correlation matrices to identify redundant attributes. The selected features should be justified, and any removed columns should be listed with the reason for removal.

Correlation indicates statistical association; by itself, it does not establish causation.

**Output:** A documented list of selected features for each analysis task.

### Step 7 — Spatial clustering with DBSCAN

**Purpose:** identify dense geographic groups of crime records and explore potential spatial concentrations.

Planned operation:

1. Select records with valid geographic coordinates.
2. Prepare the coordinate representation and distance calculation appropriate for geographic data.
3. Configure DBSCAN parameters (`eps` and `min_samples`) and document the values used.
4. Fit DBSCAN to the spatial records.
5. Identify assigned clusters and noise points.
6. Visualize the resulting clusters on a map.
7. Evaluate cluster structure with a suitable measure, such as the Silhouette Score, where the data and number of clusters make that measure valid.

The project proposal names DBSCAN and Silhouette Score. The parameter values and final scores are not specified in the README and must be reported from the actual experiment outputs.

**Output:** Cluster assignments, evaluation results, and a geographic visualization.

### Step 8 — Crime-category classification

**Purpose:** predict the selected crime-category target using suitable contextual features.

The planned algorithms are:

- Random Forest
- XGBoost
- LightGBM

Planned evaluation process:

1. Define the target column and predictor columns.
2. Exclude identifiers and features that would reveal the target or cause leakage.
3. Prepare the training features using the documented encoding and scaling steps.
4. Use Stratified K-Fold Cross-Validation, as proposed, to preserve class proportions across folds.
5. Train and evaluate each candidate algorithm under the same evaluation setup.
6. Compare the results using clearly named classification metrics and explain which model is most suitable.

The README and proposal do not provide verified accuracy, precision, recall, F1-score, hyperparameters, or final model-selection results. These must be taken from the actual model outputs rather than estimated or invented.

**Output:** A model-comparison table and documented classification results.

### Step 9 — Association-rule mining with FP-Growth

**Purpose:** discover combinations of contextual attributes that frequently occur with particular crime categories.

Planned operation:

1. Select meaningful categorical/contextual fields.
2. Convert records into a transaction or one-hot encoded representation suitable for frequent-pattern mining.
3. Apply FP-Growth with a documented minimum-support threshold.
4. Generate association rules from frequent itemsets.
5. Rank and interpret rules using:
   - **Support:** how frequently the item combination occurs.
   - **Confidence:** how often the consequent occurs when the antecedent occurs.
   - **Lift:** how much more often the antecedent and consequent occur together compared with the consequent's baseline frequency.
6. Review whether the rules are useful, sufficiently supported, and not misleading.

The proposal specifies FP-Growth and the Support, Confidence, and Lift measures. The exact thresholds and discovered rules must be copied from the executed analysis.

**Output:** Frequent itemsets, association rules, and an interpretation of selected rules.

### Step 10 — Interactive dashboard

The repository README describes a Streamlit dashboard and provides a live-dashboard link. The listed visualization technologies include Folium and Plotly.

The intended dashboard can present:

- Geographic views of crime locations or aggregate concentrations.
- Filters for supported cities, dates, categories, and other available fields.
- Temporal summaries and charts.
- Clustering outputs and hotspot visualizations.
- Classification and association-analysis summaries, when those outputs are available.

The dashboard should clearly display the data period, geographic scope, applied filters, and limitations. It should not present a model score as certainty about future events.

**Run command documented in the README:**

```bash
streamlit run dashboard/app.py
```

**Output:** Interactive dashboard served locally by Streamlit.

### Step 11 — Reporting and reproducibility

The `reports/` directory is intended for the final report and generated outputs. The report should include:

1. Project problem and objectives.
2. Exact dataset sources and data dictionary.
3. Data coverage and quality assessment.
4. Cleaning and transformation decisions, with before/after record counts.
5. Exploratory findings and visualizations.
6. DBSCAN configuration, cluster evaluation, and maps.
7. Classification setup, cross-validation process, and comparison results.
8. FP-Growth thresholds, rules, and interpretation.
9. Dashboard description and screenshots.
10. Limitations, ethical considerations, and references.

All results should be reproducible from the documented code, data files, and dependency versions.

## 6. Technologies and Dependencies

The repository README lists the following tools and libraries:

| Technology/package | Intended role in the project |
|---|---|
| Python | Main programming language |
| Pandas | Loading, cleaning, and transforming tabular data |
| NumPy | Numeric and array operations |
| Scikit-learn | Preprocessing, model evaluation, and machine-learning utilities |
| XGBoost | Classification model |
| LightGBM | Classification model |
| MLxtend | Frequent-pattern and association-rule utilities |
| Matplotlib | Static plots |
| Seaborn | Statistical visualizations |
| Jupyter / IPykernel | Interactive analysis notebooks |
| Streamlit | Dashboard application |
| Folium | Interactive geographic maps |
| Plotly | Interactive charts |

The repository's `requirements.txt` lists these packages:

```text
pandas
numpy
matplotlib
seaborn
scikit-learn
xgboost
lightgbm
mlxtend
jupyter
ipykernel
streamlit
folium
plotly
```

## 7. Installation and Running the Project

### Requirements

- Python installed on the computer.
- Git installed if cloning the repository using the command line.
- The project dependencies listed in `requirements.txt`.

### Setup

```bash
git clone https://github.com/alaboode/Data-Mining.git
cd Data-Mining
pip install -r requirements.txt
```

### Run the dashboard

```bash
streamlit run dashboard/app.py
```

### Run notebooks and scripts

Open the repository's `notebooks/` folder in Jupyter and follow the notebook order documented by the project team. The repository README currently does not list the exact notebook filenames or their execution order; add that order after reviewing the actual notebooks. Reusable modules, if any, are stored in `src/`.

## 8. Git Ignore and Repository Hygiene

The current `.gitignore` excludes common generated or machine-specific files, including:

- Python cache folders and `.pyc` files.
- Jupyter checkpoint folders.
- Virtual-environment folders (`venv/`, `.venv/`, and `env/`).
- `.env` environment-variable files.
- Operating-system files such as `.DS_Store` and `Thumbs.db`.
- IDE settings such as `.vscode/` and `.idea/`.

Keep credentials, API keys, and private environment configuration out of the repository. Do not commit large generated files unless the team has decided they belong in version control.

## 9. Expected Deliverables

The repository README lists these expected outcomes:

1. Cleaned and structured crime data.
2. Crime-hotspot detection and visualization.
3. Machine-learning classification results.
4. Association rules and discovered patterns.
5. An interactive Streamlit dashboard.
6. A final project report documenting the methodology and results.

Each item should be marked complete only after its corresponding file, result, or dashboard feature has been checked.

## 10. Current Documentation Gaps to Close

Before presenting this as a complete record of all operations, update this document with evidence from the actual files in the repository:

- Exact names and direct URLs for the datasets actually downloaded.
- The source file(s) corresponding to each data source.
- Actual row and column counts before and after cleaning.
- Actual missing-value treatment by column.
- Actual duplicate-handling procedure and counts, if performed.
- Exact date/time and geographic validation rules.
- The actual engineered feature names and definitions.
- The exact encoders, scaling method, and columns transformed.
- The exact DBSCAN `eps`, `min_samples`, distance approach, number of clusters, noise count, and valid evaluation scores.
- The classification target, features, cross-validation configuration, model parameters, and measured metrics.
- The FP-Growth minimum-support threshold, number of frequent itemsets/rules, and selected rules.
- Exact notebook and Python module filenames and their execution order.
- Dashboard pages/components and the data files they read.
- Any output figures/tables and the report filename.

Do not fill these fields with guessed values. Use the executed notebooks, scripts, logs, and saved outputs as the evidence.

## 11. References

1. Project repository: https://github.com/alaboode/Data-Mining
2. Project proposal: *Real-Time Predictive Policing and Crime Pattern Mining System for Jordanian Urban Centers*, Data Mining 902432, Al al-Bayt University, October 15, 2026.
3. The original publisher URLs for all datasets used must be added to the data-source register and cited in the final report.

---

## Documentation Status

This document is based on the repository README, the current `requirements.txt` and `.gitignore`, and the project's proposal. It separates the stated project design from results that still need to be verified in the actual notebooks, scripts, datasets, and dashboard. It should be updated whenever the implementation changes.
