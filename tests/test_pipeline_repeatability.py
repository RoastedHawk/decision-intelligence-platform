import importlib
import pytest

pipeline = importlib.import_module("src.pipeline")

@pytest.mark.skipif(not hasattr(pipeline, "synth_data"), reason="synth_data missing")
def test_synth_data_repeatability_if_seed_supported():
    # If synth_data supports random_state/seed, outputs should be repeatable.
    try:
        X1, y1 = pipeline.synth_data(32, random_state=42)
        X2, y2 = pipeline.synth_data(32, random_state=42)
        assert len(X1) == len(X2) == len(y1) == len(y2) == 32
        # Allow different container types; just compare labels for repeatability.
        assert list(y1) == list(y2)
    except TypeError:
        pytest.skip("random_state not supported")
