"""A/B testing, step 3: charts for the README.

Run from the 01-ab-testing folder (after step 2):
    pip install matplotlib
    python step3_charts.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

BASE = Path(__file__).resolve().parent
IMAGES = BASE / "images"
IMAGES.mkdir(exist_ok=True)

res = pd.read_csv(BASE / "data" / "ab_test_results.csv").set_index("metric")
metrics = ["retention_1", "retention_7"]
labels = ["Day-1", "Day-7"]

# Chart 1: retention by version
fig, axes = plt.subplots(1, 2, figsize=(9, 4))
for ax, metric, label in zip(axes, metrics, labels):
    values = res.loc[metric, ["gate_30_%", "gate_40_%"]].astype(float)
    bars = ax.bar(["gate_30", "gate_40"], values, color=["#1f77b4", "#ff7f0e"])
    ax.bar_label(bars, fmt="%.2f%%", padding=3)
    ax.set_title(f"{label} retention")
    ax.set_ylim(0, values.max() * 1.15)
    ax.set_ylabel("Players who returned (%)")
fig.tight_layout()
fig.savefig(IMAGES / "retention_by_version.png", dpi=150)

# Chart 2: difference with 95% confidence interval
diff = res.loc[metrics, "diff_points"].astype(float)
low = res.loc[metrics, "ci_low"].astype(float)
high = res.loc[metrics, "ci_high"].astype(float)

fig, ax = plt.subplots(figsize=(8, 3.5))
ax.errorbar(diff, labels, xerr=[diff - low, high - diff], fmt="o", capsize=6)
ax.axvline(0, color="grey", linestyle="--")
ax.set_title("gate_40 minus gate_30 (95% confidence interval)")
ax.set_xlabel("Difference in retention (percentage points)")
ax.margins(y=0.4)
fig.tight_layout()
fig.savefig(IMAGES / "difference_ci.png", dpi=150)

print(f"Saved 2 charts in: {IMAGES}")
