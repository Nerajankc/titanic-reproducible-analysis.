# Reproducible Titanic Survival Analysis

A complete, end-to-end, **fully reproducible** data science workflow using Python, Pandas, scikit-learn, and Jupyter.

This project loads the Titanic passenger dataset, performs cleaning + feature engineering, exploratory data analysis (EDA), and builds classification models to predict survival.

> **Reproducibility note:** The notebook is designed so that a fresh clone can be run start-to-finish and generate identical results (same train/test split and metrics) by using fixed random seeds and a consistent pipeline.

---

## Project Overview

**Goal:** Identify which factors most strongly influenced survival on the Titanic and build predictive models for passenger survival.

**Dataset:** Titanic passenger records (features like passenger class, sex, age, fare, etc.) from a public CSV source.

**Main deliverable:** `notebooks/titanic_full_analysis.ipynb` (fully executed notebook with saved outputs/figures).

---

## Setup Instructions

### Option A: pip (recommended for this assignment)

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/titanic-reproducible-analysis.git
   cd titanic-reproducible-analysis
   ```

2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   # macOS/Linux
   source .venv/bin/activate
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

   If your instructor requires `pip freeze`, regenerate the file **from your environment** after installation:
   ```bash
   pip freeze > requirements.txt
   ```

4. Run the analysis notebook:
   ```bash
   jupyter notebook
   ```
   Open: `notebooks/titanic_full_analysis.ipynb`

### Option B: conda (bonus)

If you use conda, you can also create the environment from `environment.yml`:
```bash
conda env create -f environment.yml
conda activate titanic-reproducible-analysis
jupyter notebook
```

---

## Key Findings (Summary)

- **Women** and **1st-class passengers** had dramatically higher survival rates.
- Feature engineering (e.g., **Title**, **Family_Size**, **Has_Cabin**) adds signal beyond raw columns.
- In a baseline setup, **logistic regression** typically performs competitively and is interpretable; a **decision tree** can capture non-linear interactions.

> Exact metrics are shown in the notebook and exported to `figures/model_comparison.csv`.

---

## Project Structure

```
titanic-reproducible-analysis/
├── README.md
├── requirements.txt
├── data/
│   ├── raw/
│   │   └── titanic_raw.csv
│   └── processed/
│       └── titanic_cleaned.csv
├── notebooks/
│   └── titanic_full_analysis.ipynb
├── figures/
├── src/
├── .gitignore
└── environment.yml
```

---

## Reproducing the Results

The notebook:
- Creates required folders if they don’t exist
- Downloads the dataset if `data/raw/titanic_raw.csv` is missing (and saves it)
- Generates `data/processed/titanic_cleaned.csv`
- Saves all plots to `figures/`

---

## Course Information

Course: **CS 684 Python and R for Data Science – Spring 2026**

---

## License / Academic Note

This repository is intended for coursework. If you reuse this for learning, cite the original dataset source and keep your work transparent.
