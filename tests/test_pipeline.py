from src.pipeline import synth_data, predict_proba, evaluate


def test_synth_data_shape():
    data = synth_data(n=10, seed=1)
    assert len(data) == 10
    assert all(hasattr(x, 'sessions') and hasattr(x, 'label') for x in data)


def test_probability_bounds_and_monotonicity():
    ex_low = synth_data(n=1, seed=3)[0]
    ex_high = synth_data(n=1, seed=4)[0]
    # craft a high engagement variant deterministically
    from src.pipeline import Example
    ex_low_mod = Example(sessions=1, engagement=0.1, revenue=0.0, label=0)
    ex_high_mod = Example(sessions=15, engagement=0.9, revenue=150.0, label=1)
    p_low = predict_proba(ex_low_mod)
    p_high = predict_proba(ex_high_mod)
    assert 0.0 <= p_low <= 1.0 and 0.0 <= p_high <= 1.0
    assert p_high > p_low


def test_evaluate_metrics_present():
    data = synth_data(n=30, seed=2)
    m = evaluate(data)
    assert set(m.keys()) == {"accuracy", "precision", "recall"}
    assert 0.0 <= m["accuracy"] <= 1.0

