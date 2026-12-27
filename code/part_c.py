import sys
sys.path.insert(0, ".")

from pathlib import Path
from helpers import fmt, count_distinct
from part_a import clean_data

tier2, _, _ = clean_data()

criteria = {
    "z_growth": "growth_pct",
    "z_literacy": "literacy_pct",
    "z_internet": "internet_users_pct"
}

for z_col, original_col in criteria.items():
    tier2[z_col] = (
        tier2[original_col] - tier2[original_col].mean()
    ) / tier2[original_col].std()

def weighted_score(weights):
    g, l, i = weights
    return (
        g * tier2["z_growth"]
        + l * tier2["z_literacy"]
        + i * tier2["z_internet"]
    )

tier2["score"] = weighted_score((0.40, 0.30, 0.30))

ranked = tier2.sort_values("score", ascending=False)
top10 = ranked.head(10)

columns = [
    "district_id", "state", "district",
    "z_growth", "z_literacy", "z_internet", "score"
]

top10[columns].to_csv(
    "outputs/part_c_top10.csv",
    index=False,
    float_format="%.4f"
)

base_ids = set(top10["district_id"])

alternatives = {
    "growth": (0.60, 0.20, 0.20),
    "literacy": (0.20, 0.50, 0.30),
    "digital": (0.25, 0.25, 0.50)
}

overlaps = {}
stable_ids = base_ids.copy()

for name, weights in alternatives.items():
    alternative = tier2.assign(
        alternative_score=weighted_score(weights)
    )

    alternative_ids = set(
        alternative.sort_values(
            "alternative_score", ascending=False
        ).head(10)["district_id"]
    )

    overlaps[name] = len(base_ids & alternative_ids)
    stable_ids &= alternative_ids

results = {
    "rank_1_district_id": int(ranked.iloc[0]["district_id"]),
    "rank_1_score": ranked.iloc[0]["score"],
    "rank_2_district_id": int(ranked.iloc[1]["district_id"]),
    "rank_2_score": ranked.iloc[1]["score"],
    "rank_3_district_id": int(ranked.iloc[2]["district_id"]),
    "rank_3_score": ranked.iloc[2]["score"],
    "rank_10_district_id": int(ranked.iloc[9]["district_id"]),
    "rank_10_score": ranked.iloc[9]["score"],
    "rank_11_score": ranked.iloc[10]["score"],
    "overlap_with_base_growth": overlaps["growth"],
    "overlap_with_base_literacy": overlaps["literacy"],
    "overlap_with_base_digital": overlaps["digital"],
    "stable_in_all_four_count": len(stable_ids),
    "stable_in_all_four_ids": "; ".join(
        str(x) for x in sorted(stable_ids)
    ) if stable_ids else "none",
    "top10_states_distinct": count_distinct(top10["state"])
}

output = "\n".join(
    f"{k} = {fmt(v)}" for k, v in results.items()
)

Path("outputs/part_c_results.txt").write_text(output + "\n")

print(output)
print("\nTOP 10 DISTRICTS")
print(top10[columns].to_string(index=False))
