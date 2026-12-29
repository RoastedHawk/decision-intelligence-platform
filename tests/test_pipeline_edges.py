import importlib
import pytest

pipeline = importlib.import_module("src.pipeline")

def has(*names):
    return all(hasattr(pipeline, n) for n in names)

@pytest.mark.skipif(not has("synth_data", "predict_proba"), reason="pipeline functions missing")
def test_predict_proba_empty_input():
    # Empty input should not crash; return empty or raise a ValueError/TypeError.
    try:
        out = pipeline.predict_proba([])
        assert out == [] or len(out) == 0
    except (ValueError, TypeError):
        assert True

@pytest.mark.skipif(not has("synth_data", "evaluate"), reason="pipeline functions missing")
def test_evaluate_length_mismatch():
    X, y = pipeline.synth_data(12)
    pred = [0] * 5
    with pytest.raises(Exception):
        pipeline.evaluate(y, pred)

@pytest.mark.skipif(not has("synth_data", "predict_proba", "evaluate"), reason="pipeline functions missing")
def test_evaluate_threshold_sanity():
    X, y = pipeline.synth_data(64)
    probs = pipeline.predict_proba(X)
    # Derive predictions with two thresholds; metrics should be in [0,1]
    pred_lo, pred_hi = [], []
    for p in probs:
        p1 = p[1] if hasattr(p, "__len__") else float(p)
        pred_lo.append(1 if float(p1) >= 0.30 else 0)
        pred_hi.append(1 if float(p1) >= 0.70 else 0)
    for res in (pipeline.evaluate(y, pred_lo), pipeline.evaluate(y, pred_hi)):
        if isinstance(res, dict):
            for v in res.values():
                if isinstance(v, (int, float)):
                    assert 0.0 <= float(v) <= 1.0
        elif isinstance(res, (int, float)):
            assert 0.0 <= float(res) <= 1.0
        else:
            assert res  # truthy object
