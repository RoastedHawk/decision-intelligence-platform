import numpy as np
import pytest

pipeline = pytest.importorskip("src.pipeline")


def _call_synth_data(n_samples=128, random_state=7):
    f = pipeline.synth_data
    try:
        return f(n_samples=n_samples, random_state=random_state)
    except TypeError:
        pass
    try:
        return f(n=n_samples, random_state=random_state)
    except TypeError:
        pass
    try:
        return f(size=n_samples, random_state=random_state)
    except TypeError:
        pass
    try:
        return f(n_samples, random_state)
    except TypeError:
        pass
    try:
        return f(n_samples)
    except TypeError:
        return f()


def _positive_probs(proba):
    arr = np.asarray(proba, dtype=float)
    if arr.ndim == 2 and arr.shape[1] >= 2:
        return arr[:, 1]
    return arr


def test_predict_proba_smoke():
    if not all(hasattr(pipeline, n) for n in ("synth_data", "predict_proba")):
        pytest.skip("missing expected functions")
    X, y = _call_synth_data(n_samples=128, random_state=7)
    raw = pipeline.predict_proba(X)
    proba = _positive_probs(raw)
    assert proba.shape == (X.shape[0],)
    assert np.all(np.isfinite(proba))


def test_evaluate_smoke():
    if not hasattr(pipeline, "evaluate"):
        pytest.skip("missing evaluate")
    X, y = _call_synth_data(n_samples=256, random_state=42)
    scores = pipeline.evaluate(X, y)
    assert isinstance(scores, dict)
