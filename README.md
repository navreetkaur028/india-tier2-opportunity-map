# India Tier-2 Opportunity Map

BITSoM Business Analytics with Gen & Agentic AI Capstone

## Business objective

Shortlist ten simulated Indian Tier-2 districts for a consumer-brand expansion decision, validate the underlying data, and test ranking stability under alternative strategic weights. All data is synthetic, not actual census data.

## Reproduce the analysis

Python 3.9 or newer. Install dependencies from requirements.txt. Run these commands from the repository root in order:

```bash
python3 -m pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

The generated data/ directory is excluded from submission. The scripts recreate the numerical outputs. Written findings are in docs/ and AI evidence is in agent/.

## Data fingerprint

```text
demographics_raw.csv rows = 248
digital_economy_raw.csv rows = 246
sum of population_2011 = 375457282
sum of per_capita_income_inr = 20888529
```

## Cleaning rules and reasons

1. Remove exact demographic duplicates first to prevent double-counting.
2. Count defects before any repairs so the original data-quality issues remain auditable.
3. Standardise state names to consolidate spelling variations into valid categories.
4. Replace literacy values above 100 using the median of valid de-duplicated observations, computed before replacement, to preserve usable records.
5. Replace blank internet and smartphone values with their respective observed means, calculated over the full original economy table before either imputation or joining, so incomplete digital records can be retained.
6. Inner-join the tables by district_id so scoring uses districts with both demographic and economic records.
7. Exclude joined rows with zero 2021 population because these represent missing population and cannot support a meaningful growth estimate.
8. Calculate growth as (population_2021 − population_2011) ÷ population_2011 × 100 to make relative population change comparable.
9. Restrict analysis to Tier-2 districts because this is the defined target market.

## Outputs and recommendation

The analysis retains 107 Tier-2 districts and identifies 6 stable candidates across four weighting scenarios. See the results and documents for the shortlist, limitations and business recommendation.

## AI assistance

ChatGPT assisted with drafting and debugging the analysis code for Parts A–C, interpreting results, and drafting the documentation and agent instructions. The provided scripts generate_data.py and helpers.py were retained verbatim. The student executed the scripts in Colab and reviews the outputs and written interpretation. Part D records separate baseline and guided assistant runs and independent claim verification.
