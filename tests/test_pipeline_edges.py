import numpy as np
from src.pipeline import synth_data, predict_proba, evaluate

def test_predict_proba_bounds_and_shape():
    X, y = synth_data(n_samples=128, random_state=7)
    proba = predict_proba(X)
    assert proba.shape == (X.shape[0],)
    assert np.all((proba >= 0.0) & (proba <= 1.0))

def test_evaluate_consistency():
    X, y = synth_data(n_samples=200, random_state=42)
    scores = evaluate(X, y)
    assert set(scores) >= {"roc_auc", "accuracy"}
    assert 0.0 <= scores["roc_auc"] <= 1.0
    assert 0.0 <= scores["accuracy"] <= 1.0
