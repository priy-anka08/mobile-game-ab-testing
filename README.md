# Mobile Game A/B Testing: Player Retention Analysis

## Business question
Cookie Cats is a mobile puzzle game with "gates" that make players wait or pay before continuing. Should the first gate move from level 30 to level 40?

## Data
[Mobile Games A/B Testing: Cookie Cats (Kaggle)](https://www.kaggle.com/datasets/mursideyarkin/mobile-games-ab-testing-cookie-cats)

90,189 players, randomly assigned to `gate_30` (control) or `gate_40` (test). The data file is not included in this repository. Download it and save it as `data/cookie_cats.csv`.

## Method
1. Checked for missing values and duplicate users (none found).
2. Removed 1 extreme player with more than 10,000 game rounds.
3. Checked the split between the two groups.
4. Compared Day-1 and Day-7 retention using a two-proportion z-test (5% significance level) and a bootstrap 95% confidence interval.

## Results
| Metric | gate_30 | gate_40 | Difference (points) | 95% CI | p-value | Significant |
|---|---|---|---|---|---|---|
| Day-1 retention | 44.82% | 44.23% | -0.59 | -1.24 to 0.06 | 0.074 | No |
| Day-7 retention | 19.02% | 18.20% | -0.82 | -1.32 to -0.31 | 0.0016 | Yes |

![Retention by version](images/retention_by_version.png)

![Difference with confidence interval](images/difference_ci.png)

## Recommendation
**Keep the first gate at level 30.** Moving it to level 40 was associated with significantly lower Day-7 retention.

## Limitations
- **Sample ratio mismatch:** the groups contain 44,699 and 45,489 players (p = 0.0085). The assignment process should be checked before making a final decision.
- The data has no revenue information, so the effect on in-app purchases is unknown.
- Retention is measured only on Day 1 and Day 7.

## How to run
```
pip install pandas numpy matplotlib
python step1_load_clean.py
python step2_ab_test.py
python step3_charts.py
```

## Tools
Python, pandas, NumPy, Matplotlib
