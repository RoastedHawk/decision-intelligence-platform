import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from src.pipeline import (
    Example,
    evaluate,
    predict_proba,
    sigmoid,
    synth_data,
    write_html_report,
    write_metrics_json,
    main,
)


def test_write_metrics_and_html(tmp_path: Path):
    metrics = {"accuracy": 0.8, "precision": 0.5, "recall": 0.6}
    mjson = tmp_path / "metrics.json"
    html = tmp_path / "report.html"

    write_metrics_json(mjson, metrics)
    write_html_report(html, metrics)

    assert mjson.exists() and html.exists()
    loaded = json.loads(mjson.read_text())
    assert loaded == metrics
    text = html.read_text()
    assert "Accuracy:" in text and "Precision:" in text and "Recall:" in text


def test_main_creates_reports_and_returns_zero(tmp_path: Path, monkeypatch):
    # run main() in a temp working directory
    monkeypatch.chdir(tmp_path)
    rc = main()
    assert rc == 0
    # files should be created under ./reports
    metrics_path = Path("reports/metrics.json")
    html_path = Path("reports/report.html")
    assert metrics_path.exists() and html_path.exists()
    m = json.loads(metrics_path.read_text())
    for k in ("accuracy", "precision", "recall"):
        assert k in m


def test_subprocess_module_invocation(tmp_path: Path):
    # Exercise the __main__ path: `python -m src.pipeline`
    env = os.environ.copy()
    # ensure subprocess can import src
    env["PYTHONPATH"] = str(Path(__file__).resolve().parents[1])
    res = subprocess.run(
        [sys.executable, "-m", "src.pipeline"], cwd=tmp_path, env=env
    )
    assert res.returncode == 0
    assert (tmp_path / "reports/metrics.json").exists()


def test_evaluate_edge_denominators():
    # No predicted positives, all true negatives → precision denominator would be 0 without guard
    only_neg = [Example(sessions=0, engagement=0.0, revenue=0.0, label=0) for _ in range(3)]
    m = evaluate(only_neg)
    assert m["precision"] == 0.0
    assert m["recall"] == 0.0


def test_sigmoid_extremes():
    assert sigmoid(-100) < 1e-3
    assert sigmoid(100) > 1 - 1e-3


def test_probability_monotonicity_custom():
    low = Example(sessions=1, engagement=0.1, revenue=0.0, label=0)
    high = Example(sessions=15, engagement=0.9, revenue=150.0, label=1)
    assert 0.0 <= predict_proba(low) < predict_proba(high) <= 1.0

