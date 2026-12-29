# tests/test_pipeline_edges.py
import math
import pytest

pipeline = pytest.importorskip("src.pipeline", reason="src.pipeline not found")

def _call_synth_data(n: int = 40):
    f = getattr(pipeline, "synth_data", None)
    if not callable(f):
        pytest.skip("pipeline.synth_data is missing")

    for kw in ("n_samples", "n", "size"):
        try:
            return f(**{kw: n})
        except TypeError:
            pass

    try:
        return f(n)
    except TypeError:
        pass

    return f()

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

    probs = _flatten_proba(proba)
    labels = [1 if p >= 0.5 else 0 for p in probs]

    # Try (y_true, y_proba)
    try:
        return eval_fn(y_true, probs)
    except TypeError:
        pass
    # Try named probabilities
    try:
        return eval_fn(y_true=y_true, y_proba=probs)
    except TypeError:
        pass
    # Try predicted labels
    try:
        return eval_fn(y_true=y_true, y_pred=labels)
    except TypeError:
        pass
    # Generic fallbacks
    try:
        return eval_fn(y=y_true, y_hat=labels)
    except TypeError:
        return eval_fn(y_true=y_true, y_hat=labels)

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
        assert isinstance(v, (int, float)) and math.isfinite(float(v))
