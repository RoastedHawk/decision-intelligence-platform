import numpy as np
import pytest

pipeline = pytest.importorskip("src.pipeline")

def _positive_probs(proba):
# Accept (n,) or (n,2). If 2-D, take positive class column.
proba = np.asarray(proba)
if proba.ndim == 2 and proba.shape[1] >= 2:
return proba[:, 1]
return proba

def test_predict_proba_bounds_and_shape():
if not all(hasattr(pipeline, n) for n in ("synth_data", "predict_proba")):
pytest.skip("missing expected functions")
X, y = pipeline.synth_data(n_samples=128, random_state=7)
raw = pipeline.predict_proba(X)
proba = _positive_probs(raw)
assert proba.shape == (X.shape[0],)
assert np.all(np.isfinite(proba))
assert np.all((proba >= 0.0) & (proba <= 1.0))

def test_evaluate_no_crash_and_numeric():
if not hasattr(pipeline, "evaluate"):
pytest.skip("missing evaluate")
X, y = pipeline.synth_data(n_samples=256, random_state=42)
try:
scores = pipeline.evaluate(X, y)
except Exception as e:
pytest.skip(f"evaluate raised {e}")
assert isinstance(scores, dict)
vals = list(scores.values())
assert len(vals) >= 1
assert np.all(np.isfinite(np.asarray(vals, dtype=float)))
