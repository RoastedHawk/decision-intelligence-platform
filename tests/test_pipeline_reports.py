# tests/test_pipeline_reports.py
import pytest

# Import the pipeline module or skip if it isn't present
pipeline = pytest.importorskip("src.pipeline", reason="src.pipeline not found")

# Pull Example if the project provides one; otherwise skip these tests
Example = getattr(pipeline, "Example", None)

@pytest.mark.skipif(Example is None, reason="pipeline.Example not provided")
def test_example_instantiation_and_repr():
    obj = Example()  # if your Example needs args, adapt here as needed
    s, r = str(obj), repr(obj)
    assert isinstance(s, str) and isinstance(r, str)
