# tests/test_pipeline_edges.py
from importlib import import_module
import math
import pytest

pipeline = pytest.importorskip("src.pipeline", reason="src.pipeline not found")

def _call_synth_data(n: int = 40):
    f = getattr(pipeline, "synth_data", None)
    if not callable(f):
        pytest.skip("pipeline.synth_data is missing")
    try:
        return f(n_samples=n)
    except TypeError:
        pass
    try:
        return f(n=n)
    except TypeError:
        pass
    try:
        return f(size=n)
    except TypeError:
        pass
    return f(n)

def _flatten_proba(proba):
    try:
        if len(proba) and hasattr(proba[0], "__len__"):
            return [float(row[-1]) for row in proba]
    except Exception:
        pass
    return [float(x) for x in proba]

def _call_evaluate(y_true, proba):
    eval_fn = getattr(pipeline, "evaluate", None)
    if not callable(eval_fn):
        pytest.skip("pipeline.evaluate is missing")

    # Try common calling conventions with graceful fallbacks
    probs = _flatten_proba(proba)
    labels = [1 if p >= 0.5 else 0 for p in probs]

    # (y_true, y_proba)
    try:
        return eval_fn(y_true, probs)
    except TypeError:
        pass
    # (y_true=..., y_proba=...)
    try:
        return eval_fn(y_true=y_true, y_proba=probs)
    except TypeError:
        pass
    # (y_true=..., y_pred=...)
    try:
        return eval_fn(y_true=y_true, y_pred=labels)
    except TypeError:
        pass
    # (y=..., y_hat=...) or other variants
    return eval_fn(y=y_true, y_hat=labels)

def test_predict_proba_smoke():
    predict_proba = getattr(pipeline, "predict_proba", None)
    if not callable(predict_proba):
        pytest.skip("pipeline.predict_proba is missing")

    X, _ = _call_synth_data(32)
    proba = _flatten_proba(predict_proba(X))
    assert proba and all(0.0 <= p <= 1.0 for p in proba)

def test_evaluate_numeric_metrics():
    predict_proba = getattr(pipeline, "predict_proba", None)
    if not callable(predict_proba):
        pytest.skip("pipeline.predict_proba is missing")

    X, y = _call_synth_data(48)
    proba = predict_proba(X)
    metrics = _call_evaluate(y, proba)
    assert isinstance(metrics, dict) and metrics, "evaluate should return a non-empty dict"
    for v in metrics.values():
        # Accept ints/floats that are finite; avoid strict thresholds to keep this robust
        assert isinstance(v, (int, float)) and math.isfinite(float(v))
