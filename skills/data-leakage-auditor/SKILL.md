---
name: data-leakage-auditor
version: 0.1.0
description: Audit tabular datasets and ML training pipelines for train/test data leakage, duplicate rows, constant features, and missing-value spikes. Use before training or evaluating a machine learning model.
license: MIT
---

# ML Data Leakage & Quality Auditor

## When to Use
- Before splitting a CSV dataset or training an ML model.
- When validation accuracy looks suspiciously high and target/train-test leakage is suspected.

## Workflow
1. Run `python scripts/check_dataset.py <dataset.csv>` to inspect row counts, duplicate rows, constant columns, and per-column missingness.
2. Inspect feature-engineering code for common leakage bugs:
   - Fitting scalers, imputers, or encoders *before* `train_test_split`.
   - Using future timestamps or post-outcome columns as predictors.
   - Leaving duplicate records split across both train and test sets.
3. Recommend a clean `sklearn.pipeline.Pipeline` fix and group/time-based splitting where needed.
