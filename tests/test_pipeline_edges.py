import numpy as np
from src.pipeline import synth_data, predict_proba, evaluate

def test_predict_proba_bounds_and_shape():
    X, y = synth_data(n_samples=128, random_state=7)
    proba = predict_proba(X)
    assert proba.shape == (X.shape[0],)
    assert np.all((proba >= 0.0) & (proba <= 1.0))

def test_evaluate_sane_scores():
    X, y = synth_data(n_samples=200, random_state=42)
    scores = evaluate(X, y)
    assert isinstance(scores, dict)
    assert all(isinstance(v, (int, float)) for v in scores.values())
    assert all(0.0 <= float(v) <= 1.0 for v in scores.values())
