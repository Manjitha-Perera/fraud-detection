# Fraud Detection

End-to-end machine learning project building a fraud detection system from raw data through model deployment and monitoring.

**Status:** Work in progress — building out one phase at a time.

## What this project is

A portfolio project that walks through the full lifecycle of a production ML system: data ingestion, transformation, modelling, serving, deployment, and monitoring. Built on the IEEE-CIS Fraud Detection dataset.

The goal is to demonstrate end-to-end engineering skill across the modern data science and ML stack, not just modelling.

## Tech stack

- **Language:** Python 3.12
- **Data warehouse:** Snowflake (cloud), PostgreSQL (local development)
- **Transformation:** dbt
- **Modelling:** scikit-learn, XGBoost, LightGBM, PyTorch
- **Tracking:** MLflow
- **Serving:** FastAPI, Docker
- **Deployment:** Azure ML
- **Monitoring:** Evidently
- **CI/CD:** GitHub Actions

## Project structure

```
fraud-detection/
├── data/
│   ├── raw/             # Raw downloaded data (gitignored)
│   └── processed/       # Cleaned, transformed data (gitignored)
├── docs/                # Project documentation
├── notebooks/           # Exploratory Jupyter notebooks
├── scripts/             # Utility scripts (data download, etc.)
├── src/
│   └── fraud_detection/ # Main Python package
├── tests/               # Test suite
└── pyproject.toml       # Project configuration and dependencies
```

## Roadmap

- [x] Project scaffolding (Python venv, Git, GitHub)
- [ ] Data ingestion into Postgres and Snowflake
- [ ] SQL exploration and dbt transformations
- [ ] Baseline model (logistic regression)
- [ ] Tree-based models (XGBoost, LightGBM) with experiment tracking
- [ ] Explainability with SHAP
- [ ] FastAPI serving + Docker
- [ ] Azure ML deployment
- [ ] Monitoring and drift detection
- [ ] Streamlit demo