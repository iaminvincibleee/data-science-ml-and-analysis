# Data Science, Machine Learning & Analysis

A runnable, reproducible binary-classification project using scikit-learn's built-in breast cancer dataset (no download required). It trains a baseline logistic-regression pipeline, reports holdout metrics, and saves the fitted model and metrics as artifacts.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python -m src.train --environment dev
pytest
```

The first run writes `artifacts/model.joblib` and `artifacts/metrics.json`. Choose `dev`, `sit`, `uat`, or `prod` to load the corresponding non-secret settings from `config/environments/`.

## Project layout

- `src/train.py` — data split, preprocessing/model pipeline, evaluation, and artifact output.
- `config/environments/` — environment-specific training settings; no credentials are stored here.
- `tests/` — smoke test for the end-to-end training path.
- `Dockerfile` — reproducible container entry point.

## Notes

The included dataset is provided by scikit-learn for educational use. This example is not a medical diagnostic tool. Review dataset/model licenses and limitations before adapting it to real use.
