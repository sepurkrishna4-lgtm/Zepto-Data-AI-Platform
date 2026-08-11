# Module 2 — Analytics Pipeline

## Overview

This module implements an end-to-end analytics and machine-learning workflow using
the Titanic dataset.

The workflow covers:

- Dataset profiling
- Missing-value analysis and cleaning
- Univariate and bivariate analysis
- Correlation analysis
- Visual data storytelling
- Standardization sanity check
- Classification modeling
- Imbalance handling
- Hyperparameter tuning
- Regression analysis
- Model comparison
- Complete pipeline persistence

## Files

- `01_eda.ipynb`
  - Tasks 1–6
  - Loads the Titanic dataset once
  - Profiles and cleans the dataset
  - Performs EDA
  - Produces the visual data story
  - Performs the standardization sanity check

- `02_modeling.ipynb`
  - Tasks 7–15
  - Reads `titanic.csv`
  - Performs train/test splitting
  - Builds leakage-safe preprocessing
  - Trains and evaluates classifiers
  - Handles imbalance
  - Tunes Random Forest
  - Performs fare regression
  - Saves and reloads the final pipeline

- `titanic.csv`
  - Offline fallback copy of the Titanic dataset.

- `best_model_pipeline.joblib`
  - Complete fitted preprocessing + Logistic Regression pipeline.

## Dataset Loading

The Titanic dataset is loaded exactly once in `01_eda.ipynb` using:

```python
sns.load_dataset("titanic")
