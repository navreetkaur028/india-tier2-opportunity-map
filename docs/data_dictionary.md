# Raw data dictionary

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
| --- | --- | --- | --- | --- | --- |
| Demographics | district_id | Unique district identifier and join key | Integer | Data integration lead | 10 economy-only records lack matching demographic IDs; exact duplicated demographic rows also affect uniqueness. |
| Demographics | state | State containing the district | State name | Data quality analyst | 19 raw distinct spellings condensed to 12 standard states. |
| Demographics | district | District name | Text | Market research analyst | Names are synthetic and can repeat across states; use ID for identification. |
| Demographics | city_tier | Urban tier classification | Tier-1, Tier-2, Tier-3 | Market strategy analyst | Misclassification could include a district outside the target market. |
| Demographics | population_2011 | Population at first census interval | Persons, integer | Demographic data steward | An incorrect base population distorts the growth denominator. |
| Demographics | population_2021 | Simulated population at second interval | Persons, integer | Demographic data steward | 2 zero values represent missing population; excluded after merging. |
| Demographics | literacy_pct | Share of population literate | Percent, 0–100 | Consumer insights analyst | 3 impossible values above 100 replaced with valid median 75.4000. |
| Demographics | urban_pct | Share of population living in urban areas | Percent, 0–100 | Market research analyst | District averages mask urban-rural variation within a district. |
| Digital economy | district_id | District identifier for matching demographics | Integer | Data integration lead | 10 records are unmatched to demographic records. |
| Digital economy | per_capita_income_inr | Annual average income per person | INR per person per year | Commercial finance lead | Averages hide income inequality and do not directly measure category spending. |
| Digital economy | internet_users_pct | Population share using internet | Percent, 0–100 | Digital strategy analyst | 14 blanks filled with observed mean 27.9530. |
| Digital economy | smartphone_users_pct | Population share using a smartphone | Percent, 0–100 | Digital strategy analyst | 11 blanks filled with observed mean 25.1102. |

Defect counts and imputation values are from outputs/part_a_results.txt. All records are synthetic.
