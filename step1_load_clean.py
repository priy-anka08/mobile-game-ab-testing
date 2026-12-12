"""A/B testing, step 1: load, check and clean the Cookie Cats data.

Run from the 01-ab-testing folder:
    pip install pandas
    python step1_load_clean.py
"""
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
SOURCE = BASE / "data" / "cookie_cats.csv"
OUTPUT = BASE / "data" / "cookie_cats_clean.csv"

if not SOURCE.exists():
    raise SystemExit(f"Missing file: {SOURCE}")

df = pd.read_csv(SOURCE)

print("Rows, columns:", df.shape)
print("\nColumn types:")
print(df.dtypes)
print("\nMissing values:")
print(df.isna().sum())
print("\nDuplicate user IDs:", df["userid"].duplicated().sum())
print("\nGame rounds summary:")
print(df["sum_gamerounds"].describe())

df = df.drop_duplicates(subset="userid")

# Store retention as 1 (came back) and 0 (did not)
for col in ["retention_1", "retention_7"]:
    df[col] = df[col].astype(int)

# An extreme value distorts averages of game rounds.
# Assumption: more than 10,000 rounds is not normal play.
outliers = df["sum_gamerounds"] > 10_000
print("\nExtreme players removed:", outliers.sum())
df = df[~outliers]

df.to_csv(OUTPUT, index=False)

print("\nPlayers per version:")
print(df["version"].value_counts())
print("\nRetention rate (%) per version:")
print((df.groupby("version")[["retention_1", "retention_7"]].mean() * 100).round(2))
print(f"\nSaved: {OUTPUT}")
