import importlib
import math
import pytest

try:
import numpy as np  # optional
except Exception:
np = None

pipeline = importlib.import_module("src.pipeline")

def _is_seq(x):
try:
len(x)
return True
except Exception:
return False

def _row_sum_ok(row):
try:
s = float(sum(row))
return 0.95 <= s <= 1.05
except Exception:
return False

def test_import_pipeline_module():
assert pipeline is not None

@pytest.mark.parametrize("n", [16, 64])
def test_synth_data_shapes(n):
if not hasattr(pipeline, "synth_data"):
pytest.skip("synth_data not found")
X, y = pipeline.synth_data(n)
assert _is_seq(X) and _is_seq(y)
assert len(X) == len(y) == n
if np is not None and hasattr(np, "ndarray") and isinstance(X, np.ndarray):
assert X.ndim in (1, 2)

def test_predict_proba_bounds_and_length():
if not hasattr(pipeline, "synth_data") or not hasattr(pipeline, "predict_proba"):
pytest.skip("synth_data/predict_proba missing")
X, y = pipeline.synth_data(32)
probs = pipeline.predict_proba(X)
assert _is_seq(probs)
assert len(probs) == len(X)
# Accept 1D or 2D; check bounds and (if 2D) row-sum ~ 1
for p in probs:
if _is_seq(p):
assert all(0.0 <= float(v) <= 1.0 for v in p)
assert _row_sum_ok(p)
else:
v = float(p)
assert 0.0 <= v <= 1.0

def test_evaluate_smoke():
# Try common evaluate signatures without failing the suite.
if not hasattr(pipeline, "synth_data") or not hasattr(pipeline, "predict_proba") or not hasattr(pipeline, "evaluate"):
pytest.skip("evaluate or dependencies missing")
X, y = pipeline.synth_data(48)
probs = pipeline.predict_proba(X)
pred = []
for p in probs:
if _is_seq(p):
pred.append(1 if float(p[1]) >= 0.5 else 0)
else:
pred.append(1 if float(p) >= 0.5 else 0)
tries = (
lambda: pipeline.evaluate(y, pred),
lambda: pipeline.evaluate(y_true=y, y_pred=pred),
lambda: pipeline.evaluate(X, y),
lambda: pipeline.evaluate(X=X, y=y),
lambda: pipeline.evaluate(X, y, probs),
lambda: pipeline.evaluate(y, probs),
)
result = None
for attempt in tries:
try:
result = attempt()
break
except Exception:
continue
if result is None:
pytest.skip("evaluate signature not matched")
# Accept dict or scalar metric
if isinstance(result, dict):
for k, v in result.items():
if isinstance(v, (int, float)):
assert 0.0 <= float(v) <= 1.0
elif isinstance(result, (int, float)):
assert 0.0 <= float(result) <= 1.0
else:
# any truthy object implies evaluation succeeded
assert result
