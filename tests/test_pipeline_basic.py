import numpy as np
import pytest

pipeline = pytest.importorskip("src.pipeline")


def _call_synth_data(n_samples=64, random_state=0):
    f = pipeline.synth_data
    # Try common signatures in order, falling back to defaults.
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


def test_synth_data_shapes():
    X, y = _call_synth_data(n_samples=64, random_state=0)
    assert X.shape[0] == y.shape[0]
    assert X.ndim == 2


def test_predict_proba_bounds():
    X, y = _call_synth_data(n_samples=64, random_state=1)
    proba = _positive_probs(pipeline.predict_proba(X))
    assert proba.shape == (X.shape[0],)
    assert np.all((proba >= 0.0) & (proba <= 1.0))


def test_evaluate_returns_numeric_dict():
    X, y = _call_synth_data(n_samples=64, random_state=2)
    scores = pipeline.evaluate(X, y)
    assert isinstance(scores, dict)
    assert all(isinstance(v, (int, float)) for v in scores.values())
