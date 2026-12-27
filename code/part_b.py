import sys
sys.path.insert(0, ".")

from itertools import combinations
from pathlib import Path
from helpers import fmt
from part_a import clean_data

tier2, _, _ = clean_data()

state_table = tier2.groupby("state").agg(
    districts=("district_id", "count"),
    mean_growth_pct=("growth_pct", "mean"),
    mean_literacy_pct=("literacy_pct", "mean"),
    mean_internet_pct=("internet_users_pct", "mean")
).reset_index()

state_table = state_table.sort_values(
    "mean_growth_pct", ascending=False
)

state_table.to_csv(
    "outputs/part_b_state_table.csv",
    index=False,
    float_format="%.4f"
)

indicators = [
    "growth_pct",
    "literacy_pct",
    "internet_users_pct",
    "per_capita_income_inr"
]

corr = tier2[indicators].corr()

corr.to_csv(
    "outputs/part_b_correlation.csv",
    index_label="indicator",
    float_format="%.4f"
)

pairs = [
    f"{a} & {b}"
    for a, b in combinations(indicators, 2)
    if abs(corr.loc[a, b]) > 0.70
]

growth = state_table.iloc[0]
literacy = state_table.sort_values(
    "mean_literacy_pct", ascending=False
).iloc[0]
internet = state_table.sort_values(
    "mean_internet_pct", ascending=False
).iloc[0]

results = {
    "state_count_tier2": len(state_table),
    "top_state_by_growth": growth["state"],
    "top_state_growth_pct": growth["mean_growth_pct"],
    "top_state_by_literacy": literacy["state"],
    "top_state_literacy_pct": literacy["mean_literacy_pct"],
    "top_state_by_internet": internet["state"],
    "top_state_internet_pct": internet["mean_internet_pct"],
    "corr_growth_literacy": corr.loc["growth_pct", "literacy_pct"],
    "corr_growth_internet": corr.loc["growth_pct", "internet_users_pct"],
    "corr_literacy_internet": corr.loc["literacy_pct", "internet_users_pct"],
    "corr_internet_income": corr.loc["internet_users_pct", "per_capita_income_inr"],
    "corr_literacy_income": corr.loc["literacy_pct", "per_capita_income_inr"],
    "pairs_above_0_70": "; ".join(pairs) if pairs else "none",
    "pairs_above_0_70_count": len(pairs)
}

output = "\n".join(
    f"{k} = {fmt(v)}" for k, v in results.items()
)

Path("outputs/part_b_results.txt").write_text(output + "\n")

print(output)
print("\nSTATE TABLE")
print(state_table.to_string(index=False))
print("\nCORRELATION MATRIX")
print(corr)
