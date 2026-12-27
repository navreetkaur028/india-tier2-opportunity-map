import sys
sys.path.insert(0, ".")

from pathlib import Path
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


def standardise_state(value):
    value = value.strip().lower()
    synonyms = {
        "m.p.": "Madhya Pradesh",
        "u.p.": "Uttar Pradesh",
        "tamilnadu": "Tamil Nadu",
        "w. bengal": "West Bengal",
    }
    return synonyms.get(value, value.title())


def clean_data():
    demographics = load_csv("data/demographics_raw.csv")
    economy = load_csv("data/digital_economy_raw.csv")

    fingerprint = [
        f"demographics_raw.csv rows = {len(demographics)}",
        f"digital_economy_raw.csv rows = {len(economy)}",
        f"sum of population_2011 = {int(demographics['population_2011'].sum())}",
        f"sum of per_capita_income_inr = {int(economy['per_capita_income_inr'].sum())}",
    ]

    raw_demographic_rows = len(demographics)
    demographics = drop_exact_duplicates(demographics).copy()
    demographic_rows_after_dedupe = len(demographics)

    distinct_state_spellings_before = count_distinct(demographics["state"])
    impossible_literacy = int((demographics["literacy_pct"] > 100).sum())
    zero_population_2021 = int((demographics["population_2021"] == 0).sum())
    blank_internet = int(economy["internet_users_pct"].isna().sum())
    blank_smartphone = int(economy["smartphone_users_pct"].isna().sum())

    demographics["state"] = demographics["state"].map(standardise_state)
    distinct_state_after = count_distinct(demographics["state"])

    valid_literacy = demographics["literacy_pct"] <= 100
    median_valid_literacy = demographics.loc[valid_literacy, "literacy_pct"].median()
    demographics.loc[demographics["literacy_pct"] > 100, "literacy_pct"] = median_valid_literacy

    mean_internet_observed = economy["internet_users_pct"].mean()
    mean_smartphone_observed = economy["smartphone_users_pct"].mean()
    economy["internet_users_pct"] = economy["internet_users_pct"].fillna(mean_internet_observed)
    economy["smartphone_users_pct"] = economy["smartphone_users_pct"].fillna(mean_smartphone_observed)

    merged = pd.merge(demographics, economy, on="district_id", how="inner")
    inner_merge_rows = len(merged)
    clean = merged.loc[merged["population_2021"] > 0].copy()
    clean["growth_pct"] = (
        (clean["population_2021"] - clean["population_2011"])
        / clean["population_2011"] * 100
    )
    tier2 = clean.loc[clean["city_tier"] == "Tier-2"].copy()

    results = {
        "raw_demographic_rows": raw_demographic_rows,
        "duplicate_rows": raw_demographic_rows - demographic_rows_after_dedupe,
        "demographic_rows_after_dedupe": demographic_rows_after_dedupe,
        "distinct_state_spellings_before": distinct_state_spellings_before,
        "distinct_state_after": distinct_state_after,
        "impossible_literacy": impossible_literacy,
        "zero_population_2021": zero_population_2021,
        "median_valid_literacy": median_valid_literacy,
        "blank_internet": blank_internet,
        "blank_smartphone": blank_smartphone,
        "mean_internet_observed": mean_internet_observed,
        "mean_smartphone_observed": mean_smartphone_observed,
        "economy_rows": len(economy),
        "inner_merge_rows": inner_merge_rows,
        "economy_only_rows": len(economy) - inner_merge_rows,
        "rows_after_dropping_zero_population": len(clean),
        "districts_Tier_1": int((clean["city_tier"] == "Tier-1").sum()),
        "districts_Tier_2": len(tier2),
        "districts_Tier_3": int((clean["city_tier"] == "Tier-3").sum()),
        "tier2_mean_growth_pct": tier2["growth_pct"].mean(),
        "tier2_mean_literacy_pct": tier2["literacy_pct"].mean(),
        "tier2_mean_internet_pct": tier2["internet_users_pct"].mean(),
        "tier2_mean_income_inr": tier2["per_capita_income_inr"].mean(),
    }
    return tier2, results, fingerprint


if __name__ == "__main__":
    tier2, results, fingerprint = clean_data()
    Path("outputs").mkdir(exist_ok=True)
    fingerprint_text = "\n".join(fingerprint) + "\n"
    results_text = "\n".join(f"{key} = {fmt(value)}" for key, value in results.items()) + "\n"
    Path("outputs/fingerprint.txt").write_text(fingerprint_text)
    Path("outputs/part_a_results.txt").write_text(results_text)
    print(fingerprint_text)
    print(results_text)
