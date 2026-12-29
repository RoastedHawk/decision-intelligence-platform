from src.pipeline import synth_data, predict_proba, evaluate


def test_predict_proba_smoke():
    X, y = synth_data(n=5, random_state=3)
    proba = predict_proba(X)
    assert len(proba) == len(y)


def test_evaluate_smoke():
    X, y = synth_data(n=7, random_state=4)
    proba = predict_proba(X)
    metrics = evaluate(y, proba)
    assert isinstance(metrics, dict)
