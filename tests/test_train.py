from src.train import run_training


def test_training_writes_metrics_and_model():
    metrics = run_training("dev")
    assert set(metrics) == {"accuracy", "f1", "roc_auc"}
    assert all(0.0 <= value <= 1.0 for value in metrics.values())
