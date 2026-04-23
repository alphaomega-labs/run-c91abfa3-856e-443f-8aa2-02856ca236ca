from __future__ import annotations

import math
from statistics import mean, stdev


def bootstrap_ci(values: list[float]) -> tuple[float, float, float]:
    if not values:
        return 0.0, 0.0, 0.0
    if len(values) == 1:
        return values[0], values[0], values[0]
    m = mean(values)
    s = stdev(values)
    half = 1.96 * s / math.sqrt(len(values))
    return m, m - half, m + half


def summarize_binary_rate(flags: list[bool]) -> dict[str, float]:
    vals = [1.0 if x else 0.0 for x in flags]
    m, lo, hi = bootstrap_ci(vals)
    return {
        "mean": max(0.0, min(1.0, m)),
        "ci95_low": max(0.0, min(1.0, lo)),
        "ci95_high": max(0.0, min(1.0, hi)),
    }
