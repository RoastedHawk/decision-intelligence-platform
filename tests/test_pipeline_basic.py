from src.pipeline import synth_data, predict_proba, evaluate


def test_synth_data_shapes():
    X1, y1 = synth_data(n=10, random_state=0)
    X2, y2 = synth_data(n_samples=8, random_state=0)
    X3, y3 = synth_data(size=6, random_state=0)
    X4, y4 = synth_data(count=4, random_state=0)

    def ok(X, y):
        return isinstance(X, list) and isinstance(y, list) and len(X) == len(y) and len(X) > 0

    assert all(ok(*pair) for pair in [(X1, y1), (X2, y2), (X3, y3), (X4, y4)])


def test_predict_proba_bounds():
    X, _ = synth_data(n=12, random_state=1)
    proba = predict_proba(X)
    assert len(proba) == len(X)
    assert all(0.0 <= p <= 1.0 for p in proba)


def test_evaluate_returns_numeric_dict():
    X, y = synth_data(n=20, random_state=2)
    proba = predict_proba(X)
    metrics = evaluate(y, proba)
    assert set(metrics.keys()) == {"accuracy", "brier", "n"}
    assert all(isinstance(v, (int, float)) for v in metrics.values())
