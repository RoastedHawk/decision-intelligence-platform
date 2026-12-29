# tests/test_pipeline_reports.py
import pytest

example_mod = pytest.importorskip("src.pipeline", reason="pipeline module missing")
Example = getattr(example_mod, "Example", None)

@pytest.mark.skipif(Example is None, reason="Example not in pipeline")
def test_example_runs_and_returns_metrics():
    ex = Example(title="Smoke")
    metrics = ex.run(n=20)
    assert isinstance(metrics, dict)
    # keys are stable and numeric
    assert set(metrics.keys()) == {"accuracy", "brier", "n"}
    assert all(isinstance(v, (int, float)) for v in metrics.values())
