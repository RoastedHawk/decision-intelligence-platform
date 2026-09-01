from __future__ import annotations

import json
from dataclasses import dataclass
from math import exp
from pathlib import Path
from random import Random
from typing import List, Dict


@dataclass
class Example:
    sessions: int
    engagement: float  # 0..1
    revenue: float     # dollars
    label: int         # retained (1) vs not (0)


def sigmoid(x: float) -> float:
    return 1.0 / (1.0 + exp(-x))


def synth_data(n: int = 200, seed: int = 0) -> List[Example]:
    rng = Random(seed)
    data: List[Example] = []
    for _ in range(n):
        sessions = rng.randint(1, 20)
        engagement = round(rng.random(), 3)
        revenue = round(rng.uniform(0, 200), 2)
        # ground-truth latent score (deterministic)
        score = 0.08 * sessions + 0.9 * engagement + 0.002 * revenue - 0.7
        label = 1 if score >= 0 else 0
        data.append(Example(sessions, engagement, revenue, label))
    return data


def predict_proba(ex: Example) -> float:
    # fixed, interpretable weights (no training to keep deterministic)
    z = 0.1 * ex.sessions + 1.0 * ex.engagement + 0.003 * ex.revenue - 0.9
    return sigmoid(z)


def evaluate(data: List[Example]) -> Dict[str, float]:
    tp = fp = tn = fn = 0
    for ex in data:
        p = predict_proba(ex)
        y = 1 if p >= 0.5 else 0
        if y == 1 and ex.label == 1:
            tp += 1
        elif y == 1 and ex.label == 0:
            fp += 1
        elif y == 0 and ex.label == 0:
            tn += 1
        else:
            fn += 1
    total = max(1, tp + fp + tn + fn)
    acc = (tp + tn) / total
    prec = tp / max(1, tp + fp)
    rec = tp / max(1, tp + fn)
    return {"accuracy": acc, "precision": prec, "recall": rec}


def write_metrics_json(out: Path, metrics: Dict[str, float]) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(metrics, indent=2))


def write_html_report(out: Path, metrics: Dict[str, float]) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    html = f"""
<!doctype html>
<meta charset='utf-8'>
<title>Decision Intelligence Report</title>
<style>body{{font-family:system-ui,Arial;max-width:720px;margin:40px auto;line-height:1.5}}</style>
<h1>Decision Intelligence Report</h1>
<p>Deterministic baseline metrics on synthetic data.</p>
<ul>
  <li>Accuracy: {metrics['accuracy']:.3f}</li>
  <li>Precision: {metrics['precision']:.3f}</li>
  <li>Recall: {metrics['recall']:.3f}</li>
  <li>Generated: static offline pipeline</li>
  </ul>
"""
    out.write_text(html)


def main() -> int:
    data = synth_data(n=200, seed=42)
    metrics = evaluate(data)
    write_metrics_json(Path("reports") / "metrics.json", metrics)
    write_html_report(Path("reports") / "report.html", metrics)
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())

