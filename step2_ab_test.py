"""A/B testing, step 2: is the retention difference real or chance?

Run from the 01-ab-testing folder (after step 1):
    python step2_ab_test.py
"""
from math import erfc, sqrt
from pathlib import Path

import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parent
df = pd.read_csv(BASE / "data" / "cookie_cats_clean.csv")

a = df[df["version"] == "gate_30"]  # control
b = df[df["version"] == "gate_40"]  # test


def p_value(z):
    """Two-sided p-value for a z score."""
    return erfc(abs(z) / sqrt(2))


# 1. Sample ratio check: was the split close to 50/50?
z_split = (len(a) - len(b)) / sqrt(len(a) + len(b))
print(f"Split: gate_30 = {len(a):,}, gate_40 = {len(b):,}, p-value = {p_value(z_split):.4f}")

# 2. Two-proportion z-test and bootstrap
rng = np.random.default_rng(42)
results = []

for metric in ["retention_1", "retention_7"]:
    n_a, n_b = len(a), len(b)
    p_a, p_b = a[metric].mean(), b[metric].mean()
    diff = p_b - p_a

    pooled = (a[metric].sum() + b[metric].sum()) / (n_a + n_b)
    z = diff / sqrt(pooled * (1 - pooled) * (1 / n_a + 1 / n_b))

    # Resampling 0/1 values is the same as drawing from a binomial
    boot = rng.binomial(n_b, p_b, 10_000) / n_b - rng.binomial(n_a, p_a, 10_000) / n_a
    low, high = np.percentile(boot, [2.5, 97.5])

    results.append({
        "metric": metric,
        "gate_30_%": round(p_a * 100, 2),
        "gate_40_%": round(p_b * 100, 2),
        "diff_points": round(diff * 100, 2),
        "ci_low": round(low * 100, 2),
        "ci_high": round(high * 100, 2),
        "p_value": round(p_value(z), 4),
        "significant_at_5%": p_value(z) < 0.05,
        "prob_gate_30_better_%": round((boot < 0).mean() * 100, 1),
    })

summary = pd.DataFrame(results)
print()
print(summary.set_index("metric").T.to_string())
summary.to_csv(BASE / "data" / "ab_test_results.csv", index=False)
print("\nSaved: data/ab_test_results.csv")
