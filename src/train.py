"""Train and evaluate a reproducible scikit-learn classification baseline."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import joblib
import yaml
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]


def run_training(environment: str) -> dict[str, float]:
    config_path = ROOT / "config" / "environments" / f"{environment}.yaml"
    with config_path.open(encoding="utf-8") as config_file:
        config = yaml.safe_load(config_file)

    dataset = load_breast_cancer(as_frame=True)
    x_train, x_test, y_train, y_test = train_test_split(
        dataset.data,
        dataset.target,
        test_size=config["test_size"],
        random_state=config["random_seed"],
        stratify=dataset.target,
    )
    model = make_pipeline(
        StandardScaler(), LogisticRegression(max_iter=config["max_iterations"])
    )
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    probabilities = model.predict_proba(x_test)[:, 1]
    metrics = {
        "accuracy": float(accuracy_score(y_test, predictions)),
        "f1": float(f1_score(y_test, predictions)),
        "roc_auc": float(roc_auc_score(y_test, probabilities)),
    }

    artifacts = ROOT / config["artifact_dir"]
    artifacts.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, artifacts / "model.joblib")
    (artifacts / "metrics.json").write_text(
        json.dumps(metrics, indent=2) + "\n", encoding="utf-8"
    )
    return metrics


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--environment", choices=("dev", "sit", "uat", "prod"), default="dev")
    args = parser.parse_args()
    print(json.dumps(run_training(args.environment), indent=2))


if __name__ == "__main__":
    main()
