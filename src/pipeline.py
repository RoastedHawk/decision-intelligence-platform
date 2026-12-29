from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Sequence, Tuple
import math
import random


def _resolve_n(
    n: int | None,
    n_samples: int | None,
    size: int | None,
    count: int | None,
) -> int:
    for v in (n, n_samples, size, count):
        if v is not None:
            return int(v)
    return 100


def synth_data(
    n: int | None = None,
    n_samples: int | None = None,
    size: int | None = None,
    count: int | None = None,
    random_state: int = 42,
) -> Tuple[List[List[float]], List[int]]:
    k = _resolve_n(n, n_samples, size, count)
    rng = random.Random(random_state)

    X: List[List[float]] = []
    y: List[int] = []
    for _ in range(k):
        a = rng.random()
        b = rng.random()
        X.append([a, b])
        y.append(1 if a + b + (rng.random() - 0.5) * 0.1 > 1.0 else 0)
    return X, y


def predict_proba(X: Sequence[Sequence[float]]) -> List[float]:
    out: List[float] = []
    for row in X:
        s = float(sum(row)) / max(1.0, len(row))
        p = 1.0 / (1.0 + math.exp(-4.0 * (s - 0.5)))
        if p < 0.0:
            p = 0.0
        elif p > 1.0:
            p = 1.0
        out.append(p)
    return out


def evaluate(y_true: Sequence[int], proba: Sequence[float]) -> Dict[str, float]:
    if len(y_true) != len(proba):
        raise ValueError("y_true and proba must have the same length")

    y_pred = [1 if p >= 0.5 else 0 for p in proba]
    acc = sum(int(t == p) for t, p in zip(y_true, y_pred)) / float(len(y_true) or 1)
    brier = sum((t - p) ** 2 for t, p in zip(y_true, proba)) / float(len(y_true) or 1)
    return {"accuracy": round(acc, 3), "brier": round(brier, 3), "n": float(len(y_true))}


@dataclass
class Example:
    title: str = "Demo Evaluation"

    def run(self, n: int = 50) -> Dict[str, float]:
        X, y = synth_data(n=n, random_state=0)
        proba = predict_proba(X)
        return evaluate(y, proba)


__all__ = ["synth_data", "predict_proba", "evaluate", "Example"]
