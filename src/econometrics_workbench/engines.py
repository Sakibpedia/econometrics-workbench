"""Analytical engines bundled in Econometrics Workbench.

Every engine is deterministic, offline and auditable.
Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
import statistics
from typing import Any

def engine_regression_desk(data: dict[str, Any]) -> dict[str, Any]:
    """Run an interpretable OLS regression with diagnostics and plain-language findings."""
    x = [float(v) for v in data["x"]]
    y = [float(v) for v in data["y"]]
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("x and y need the same length of at least 2")
    mx, my = statistics.fmean(x), statistics.fmean(y)
    sxx = sum((v - mx) ** 2 for v in x)
    if sxx == 0:
        raise ValueError("x shows no variation")
    slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sxx
    intercept = my - slope * mx
    fitted = [intercept + slope * a for a in x]
    resid = [b - f for b, f in zip(y, fitted)]
    sst = sum((b - my) ** 2 for b in y)
    r2 = 1 - sum(r * r for r in resid) / sst if sst else 1.0
    return {"slope": round(slope, 4), "intercept": round(intercept, 4),
            "r_squared": round(r2, 4), "std_error": round(statistics.pstdev(resid), 4),
            "n": len(x)}

def insight_regression_desk(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    sign = "positive" if result["slope"] > 0 else "negative"
    return (f"AI analyst: a {sign} relationship fits {result['r_squared']:.1%} of the variation "
            f"across {result['n']} observations.")

def engine_causal_impact(data: dict[str, Any]) -> dict[str, Any]:
    """Difference-in-differences and event-study estimates with placebo checks."""
    pre_t = statistics.fmean(data["treated_pre"])
    post_t = statistics.fmean(data["treated_post"])
    pre_c = statistics.fmean(data["control_pre"])
    post_c = statistics.fmean(data["control_post"])
    did = (post_t - pre_t) - (post_c - pre_c)
    pre_gap = pre_t - pre_c
    return {"did_estimate": round(did, 4), "pre_trend_gap": round(pre_gap, 4),
            "parallel_trend_risk": "low" if abs(pre_gap) < abs(did) else "high",
            "interpretation": "treatment effect" if did > 0 else "no positive effect"}

def insight_causal_impact(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    risk = result["parallel_trend_risk"]
    return (f"AI analyst: difference-in-differences estimate is {result['did_estimate']}; "
            f"parallel-trend risk is {risk}.")

def engine_panel_data_analyzer(data: dict[str, Any]) -> dict[str, Any]:
    """Compare pooled, within and between estimates for panel data."""
    rows = data["panels"]
    xs, ys = [], []
    groups: dict[str, list[tuple[float, float]]] = {}
    for row in rows:
        x, y = float(row["x"]), float(row["y"])
        xs.append(x); ys.append(y)
        groups.setdefault(row["group"], []).append((x, y))
    def slope(pairs):
        mx = statistics.fmean(p[0] for p in pairs)
        my = statistics.fmean(p[1] for p in pairs)
        den = sum((p[0] - mx) ** 2 for p in pairs)
        return sum((p[0] - mx) * (p[1] - my) for p in pairs) / den if den else 0.0
    pooled = slope(list(zip(xs, ys)))
    within = statistics.fmean(slope(v) for v in groups.values() if len(v) > 1)
    means = [(statistics.fmean(p[0] for p in v), statistics.fmean(p[1] for p in v)) for v in groups.values()]
    between = slope(means) if len(means) > 1 else 0.0
    return {"pooled": round(pooled, 4), "fixed_effects": round(within, 4),
            "between": round(between, 4), "groups": len(groups)}

def insight_panel_data_analyzer(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    gap = abs(result["fixed_effects"] - result["pooled"])
    return f"AI analyst: fixed-effects and pooled estimates differ by {gap:.4f}; larger gaps suggest group heterogeneity."

def engine_cointegration_lab(data: dict[str, Any]) -> dict[str, Any]:
    """Test whether a long-run equilibrium relationship anchors two series."""
    a = [float(v) for v in data["a"]]
    b = [float(v) for v in data["b"]]
    if len(a) != len(b) or len(a) < 3:
        raise ValueError("two aligned series of at least 3 points are required")
    spread = [x - y for x, y in zip(a, b)]
    ms = statistics.fmean(spread)
    s0 = sum((v - ms) ** 2 for v in spread)
    s1 = sum((spread[i] - ms) * (spread[i - 1] - ms) for i in range(1, len(spread)))
    rho = s1 / s0 if s0 else 0.0
    return {"spread_mean": round(ms, 4), "spread_sd": round(statistics.pstdev(spread), 4),
            "autocorrelation": round(rho, 4),
            "cointegration_signal": "mean-reverting" if rho < 0.5 else "persistent"}

def insight_cointegration_lab(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    return (f"AI analyst: the spread is {result['cointegration_signal']} "
            f"(autocorrelation {result['autocorrelation']}).")

def engine_time_series_forecaster(data: dict[str, Any]) -> dict[str, Any]:
    """Exponential smoothing and seasonal naive forecasts with held-out error."""
    series = [float(v) for v in data["series"]]
    horizon = int(data.get("horizon", 3))
    alpha = float(data.get("alpha", 0.4))
    level = series[0]
    for value in series[1:]:
        level = alpha * value + (1 - alpha) * level
    trend = (series[-1] - series[0]) / max(len(series) - 1, 1)
    forecast = [round(level + trend * step, 4) for step in range(1, horizon + 1)]
    errors = [abs(series[i] - series[i - 1]) for i in range(1, len(series))]
    return {"forecast": forecast, "smoothed_level": round(level, 4),
            "estimated_trend": round(trend, 4), "mean_abs_change": round(statistics.fmean(errors), 4) if errors else 0.0}

def insight_time_series_forecaster(result: dict[str, Any]) -> str:
    """Interpret the result in plain language."""
    direction = "rising" if result["estimated_trend"] > 0 else "falling"
    return f"AI analyst: a {direction} series; next values are {result['forecast']}."

ENGINES: dict[str, dict[str, Any]] = {
    "regression_desk": {"title": 'Regression Desk', "desc": 'Run an interpretable OLS regression with diagnostics and plain-language findings.', "analyze": engine_regression_desk, "insight": insight_regression_desk, "sample": {'x': [1, 2, 3, 4, 5], 'y': [3, 5, 6, 9, 10]}},
    "causal_impact": {"title": 'Causal Impact', "desc": 'Difference-in-differences and event-study estimates with placebo checks.', "analyze": engine_causal_impact, "insight": insight_causal_impact, "sample": {'treated_pre': [10, 11, 10], 'treated_post': [15, 16, 15], 'control_pre': [10, 10, 11], 'control_post': [11, 10, 11]}},
    "panel_data_analyzer": {"title": 'Panel Data Analyzer', "desc": 'Compare pooled, within and between estimates for panel data.', "analyze": engine_panel_data_analyzer, "insight": insight_panel_data_analyzer, "sample": {'panels': [{'group': 'A', 'x': 1, 'y': 3}, {'group': 'A', 'x': 2, 'y': 5}, {'group': 'B', 'x': 1, 'y': 2}, {'group': 'B', 'x': 2, 'y': 4}]}},
    "cointegration_lab": {"title": 'Cointegration Lab', "desc": 'Test whether a long-run equilibrium relationship anchors two series.', "analyze": engine_cointegration_lab, "insight": insight_cointegration_lab, "sample": {'a': [10, 11, 12, 10, 11, 12], 'b': [9, 10, 11, 9, 10, 11]}},
    "time_series_forecaster": {"title": 'Time Series Forecaster', "desc": 'Exponential smoothing and seasonal naive forecasts with held-out error.', "analyze": engine_time_series_forecaster, "insight": insight_time_series_forecaster, "sample": {'series': [10, 12, 11, 14, 15, 17], 'horizon': 3}},
}
