# tests/test_pipeline_basic.py
import pytest

# Import the pipeline module or skip if it isn't present
pipeline = pytest.importorskip("src.pipeline", reason="src.pipeline not found")

def _call_synth_data(n: int = 50):
    """Call synth_data regardless of its signature."""
    f = getattr(pipeline, "synth_data", None)
    if not callable(f):
        pytest.skip("pipeline.synth_data is missing")

    # Try common keyword names
    for kw in ("n_samples", "n", "size"):
        try:
            return f(**{kw: n})
        except TypeError:
            pass

    # Try positional
    try:
        return f(n)
    except TypeError:
        pass

    # Final fallback: no-arg variant
    return f()

def _flatten_proba(proba):
    """Return a 1-D list of probabilities in [0,1]. Handles [p] or [p0,p1] rows."""
    try:
        if len(proba) and hasattr(proba[0], "__len__"):
            return [float(row[-1]) for row in proba]
    except Exception:
        pass
    return [float(x) for x in proba]

def test_synth_data_shapes():
    X, y = _call_synth_data(60)
    assert len(X) == len(y) and len(X) > 0

def test_predict_proba_bounds():
    predict_proba = getattr(pipeline, "predict_proba", None)
    if not callable(predict_proba):
        pytest.skip("pipeline.predict_proba is missing")

    X, _ = _call_synth_data(40)
    proba = _flatten_proba(predict_proba(X))
    assert all(0.0 <= p <= 1.0 for p in proba), "probabilities must be in [0, 1]"
