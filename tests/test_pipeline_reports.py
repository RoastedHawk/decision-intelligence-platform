import pytest

pipeline = pytest.importorskip("src.pipeline", reason="pipeline module missing")
Example = getattr(pipeline, "Example", None)


@pytest.mark.skipif(Example is None, reason="Example not in pipeline")
def test_example_runs_and_returns_metrics():
    ex = Example(title="Smoke")
    metrics = ex.run(n=20)
    assert set(metrics.keys()) == {"accuracy", "brier", "n"}
