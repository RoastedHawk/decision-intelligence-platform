# tests/test_pipeline_reports.py
import pytest

pipeline = pytest.importorskip("src.pipeline", reason="src.pipeline not found")
Example = getattr(pipeline, "Example", None)

@pytest.mark.skipif(Example is None, reason="pipeline.Example not provided")
def test_example_instantiation_and_repr():
    obj = Example()  # adapt args here if your Example needs them
    s, r = str(obj), repr(obj)
    assert isinstance(s, str) and isinstance(r, str)
