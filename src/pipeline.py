# src/pipeline.py
from __future__ import annotations

import math
import random
from typing import Iterable, List, Sequence, Tuple, Union

Number = Union[int, float]


def _sigmoid(z: float) -> float:
    # Numerically stable for moderate z; sufficient for tiny demo models
    return 1.0 / (1.0 + math.exp(-z))


def _flatten_proba(
    proba: Sequence[Union[Number, Sequence[Number]]]
) -> List[float]:
    """
    Accepts either a 1-D list of positive-class probabilities [p, ...]
    or a 2-D list [[p0, p1], ...]. Returns 1-D list of p1.
    """
    if not proba:
        return []
    first = proba[0]
    try:
        # 2D rows -> last column (positive class)
        if hasattr(first, "__len__"):
            return [float(row[-1]) for row in proba]  # type: ignore[index]
    except Exception:
        pass
    # Already 1D
    return [float(x) for x in proba]  # type: ignore[arg-type]


def synth_data(
    n: int = 100,
    *,
    n_samples: int | None = None,
    size: int | None = None,
    count: int | None = None,
    random_state: int = 7,
) -> Tuple[List[List[float]], List[int]]:
    """
    Flexible data generator that accepts multiple common argument names.
    Returns (X, y) where X is a list of [x1, x2] and y in {0,1}.
    """
    m = n_samples or size or count or n
    if m <= 0:
        raise ValueError("number of samples must be > 0")

    rng = random.Random(random_state)
    X: List[List[float]] = []
    y: List[int] = []

    # Simple, deterministic-ish boundary with light noise
    for _ in range(int(m)):
        x1 = rng.uniform(-1.0, 1.0)
        x2 = rng.uniform(-1.0, 1.0)
        # True boundary: x1 + 0.8*x2 + noise
        z = x1 + 0.8 * x2 + rng.gauss(0.0, 0.15)
        yi = 1 if z >= 0 else 0
        X.append([x1, x2])
        y.append(yi)

    return X, y


def predict_proba(X: Iterable[Sequence[Number]]) -> List[List[float]]:
    """
    Toy probabilistic model. Uses a fixed linear scoring function and
    returns two-column probabilities [[p0, p1], ...].
    """
    probs: List[List[float]] = []
    for row in X:
        # Linear score with a bias; scale to keep scores in a reasonable range
        s = 1.2 * float(row[0]) + 0.9 * float(row[1]) + 0.1
        p1 = _sigmoid(2.0 * s)  # sharpen separation a bit
        p0 = 1.0 - p1
        probs.append([p0, p1])
    return probs


def evaluate(
    y_true: Sequence[int],
    y_pred_or_proba: Sequence[Union[Number, Sequence[Number]]],
) -> dict:
    """
    Evaluates either probabilities or predicted labels.
    Returns a small numeric metrics dict.
    """
    probs = _flatten_proba(y_pred_or_proba)
    if probs:
        y_pred = [1 if p >= 0.5 else 0 for p in probs]
    else:
        # If caller passed labels instead of probabilities
        y_pred = [int(v) for v in y_pred_or_proba]  # type: ignore[list-item]
        probs = [0.5 for _ in y_pred]  # neutral probs for derived metrics

    if len(y_true) != len(y_pred):
        raise ValueError("y_true and predictions/probabilities have different lengths")

    n = len(y_true)
    correct = sum(int(a == b) for a, b in zip(y_true, y_pred))
    accuracy = correct / n if n else 0.0

    # Simple negative log-likelihood with epsilon clamp
    eps = 1e-10
    nll = 0.0
    for yt, p1 in zip(y_true, probs):
        p1c = min(max(p1, eps), 1.0 - eps)
        nll += -math.log(p1c if yt == 1 else (1.0 - p1c))
    nll /= n if n else 1.0

    return {
        "n": n,
        "accuracy": accuracy,
        "nll": nll,
    }


__all__ = ["synth_data", "predict_proba", "evaluate"]
