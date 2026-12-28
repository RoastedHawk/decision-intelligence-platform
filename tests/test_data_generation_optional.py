import pytest

dp = pytest.importorskip("pandas")
np = pytest.importorskip("numpy")

from src.data_generation import generate_users


def test_generate_users_shape_and_columns():
    df = generate_users(n_users=100, random_seed=0)
    assert len(df) == 100
    for col in [
        "user_id",
        "country",
        "device_type",
        "sessions",
        "engagement_score",
        "revenue",
        "retained_30_days",
    ]:
        assert col in df.columns
