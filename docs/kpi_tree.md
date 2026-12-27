# KPI tree — launch attractiveness

## North Star

| Metric | Formula and current value | Owner | Purpose |
|---|---|---|---|
| Launch attractiveness of the shortlist | Mean of the ten `score` values in outputs/part_c_top10.csv = 1.2813 | Market expansion lead | Prioritises the district shortlist for investigation. |

## Influencing metrics

All values are means calculated over the ten rows in outputs/part_c_top10.csv.

| Metric | Formula and current value | Owner | How it influences the North Star |
|---|---|---|---|
| Relative population growth | Mean z_growth = 1.5227 | Market research analyst | Higher relative growth raises the weighted score with weight 0.40. |
| Relative literacy | Mean z_literacy = 1.2624 | Consumer insights analyst | Higher relative literacy raises the weighted score with weight 0.30. |
| Relative internet adoption | Mean z_internet = 0.9782 | Digital strategy analyst | Higher relative internet adoption raises the weighted score with weight 0.30. |

Reconciliation using the means shown above:
0.40 × 1.5227 + 0.30 × 1.2624 + 0.30 × 0.9782 ≈ 1.2812, reproducing the mean score 1.2813 up to rounding.

Raising the Tier-2 pool means alone does not raise the North Star because each z-score is centred on its own pool mean. Only a district's position relative to that pool moves its score.

## Guardrails

All source keys are in outputs/part_a_results.txt.

| Guardrail | Formula and current value | Owner | Risk when maximising the North Star |
|---|---|---|---|
| Tier-2 mean purchasing power | tier2_mean_income_inr = INR 85338.1682 per person annually | Commercial finance lead | High-scoring districts could have weak purchasing power if income is ignored. |
| Share of imputed internet values | blank_internet / economy_rows = 14 / 246 × 100 = 5.6911% | Data quality analyst | Pushing the score without checking imputation may favour districts whose digital indicator is uncertain. |
| Economy-only districts lost at join | economy_only_rows = 10 | Data integration lead | Optimising over matched records could hide attractive districts excluded for missing demographic records. |
| Districts lost to zero population rule | inner_merge_rows minus rows_after_dropping_zero_population = 236 − 234 = 2 | Demographic data steward | Optimising the remaining pool could obscure missing population coverage that changes the eligible population. |

The KPI tree is prescriptive because it frames how to prioritise candidate markets using observed indicators; Part C adds the weighted ranking and tests its sensitivity to alternative weights.
