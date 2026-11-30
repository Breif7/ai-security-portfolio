# 01 – ML Intrusion Detection

**Status:** Planned

## Goal

Build and evaluate machine learning models that detect network intrusions and anomalies, with a focus on how they would behave in a real SOC: precision, recall, and the cost of false positives.

## Datasets and tools

- Datasets: [CICIDS2017](https://www.unb.ca/cic/datasets/ids-2017.html), [UNSW-NB15](https://research.unsw.edu.au/projects/unsw-nb15-dataset)
- Tools: Python, pandas, scikit-learn, XGBoost / LightGBM, an unsupervised baseline (Isolation Forest or autoencoder), Jupyter

## Deliverables

- Reproducible data preparation pipeline (datasets downloaded by script, not committed)
- Supervised and unsupervised models compared on the same splits
- Metrics: precision, recall, F1, ROC-AUC, PR-AUC, per-attack-class results
- False-positive analysis: which benign traffic gets flagged and why
- Cross-dataset test (train on one dataset, test on the other) to check generalization
- Write-up of results and limitations
