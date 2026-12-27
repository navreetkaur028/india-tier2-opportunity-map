# Chart specifications

## Chart 1 — State-level growth comparison
Question: Which states have the highest average Tier-2 population growth?
A horizontal bar chart is appropriate for comparisons across categories. The y-axis shows state names and the x-axis shows mean growth in percent. Start the x-axis at zero so bar lengths represent proportional differences, avoiding an exaggerated lie factor above 1. Use a single accessible blue hue, with saturation optionally used for relative magnitude. No rainbow palette.

Source: outputs/part_b_state_table.csv.

| state | mean_growth_pct |
| --- | --- |
| Tamil Nadu | 15.7766 |
| Odisha | 13.3074 |
| West Bengal | 12.2599 |
| Madhya Pradesh | 11.7846 |
| Rajasthan | 11.0295 |
| Kerala | 10.8830 |
| Punjab | 10.7597 |
| Gujarat | 10.4663 |
| Uttar Pradesh | 9.9677 |
| Karnataka | 9.9246 |
| Maharashtra | 9.7517 |
| Bihar | 9.7468 |

## Chart 2 — District shortlist comparison
Question: Which districts rank highest and which are stable under alternative weights?
A horizontal bar chart compares scores across the shortlisted districts. The y-axis shows district names and IDs; the x-axis is the dimensionless weighted z-score. Use a zero baseline so lengths are proportional to score. Use blue for stable and orange for borderline, with text labels as well as colour. This avoids dependence on colour vision alone.

Source: outputs/part_c_top10.csv and outputs/part_c_results.txt (stability classification).

| district_id | district | state | score | stability |
| --- | --- | --- | --- | --- |
| 1225 | Jainagar | West Bengal | 1.9207 | Stable |
| 1130 | Jaigarh | Tamil Nadu | 1.5845 | Stable |
| 1150 | Surnagar | Kerala | 1.5521 | Stable |
| 1146 | Shivgarh | Kerala | 1.3984 | Stable |
| 1123 | Devora | Tamil Nadu | 1.2279 | Stable |
| 1148 | Devganj | Kerala | 1.1946 | Stable |
| 1210 | Bhaur | Odisha | 1.0724 | Borderline |
| 1125 | Lakpally | Tamil Nadu | 1.0523 | Borderline |
| 1142 | Laknagar | Kerala | 0.9229 | Borderline |
| 1167 | Ramwada | Punjab | 0.8868 | Borderline |

## Chart 3 — Indicator relationships
Question: Which market indicators overlap?
A correlation heatmap displays relationships between variables. Both axes list indicator names; each cell contains the unitless Pearson coefficient on a fixed scale from −1 to +1. A bar baseline is not applicable to a matrix; use zero as the neutral midpoint and symmetric limits, so positive and negative values are shown without exaggeration. Use a blue-orange diverging palette with saturation representing coefficient magnitude and print each coefficient for accessibility. Outline associations crossing absolute 0.70.

Source: outputs/part_b_correlation.csv.

| indicator | growth_pct | literacy_pct | internet_users_pct | per_capita_income_inr |
| --- | --- | --- | --- | --- |
| growth_pct | 1.0000 | 0.1664 | -0.0237 | 0.0356 |
| literacy_pct | 0.1664 | 1.0000 | 0.4018 | 0.3111 |
| internet_users_pct | -0.0237 | 0.4018 | 1.0000 | 0.8077 |
| per_capita_income_inr | 0.0356 | 0.3111 | 0.8077 | 1.0000 |

## Dashboard layout

Use a tiled layout, with state growth on the left, district scores on the right and the correlation heatmap below. Selecting a state in Chart 1 filters Chart 2 to shortlisted districts in that state; the global correlation matrix remains fixed because it informs the original pool-wide weighting decision. A state selection filter with an All states option and a stability filter for Chart 2 allow readers to explore the shortlist. Keep the axes and scales consistent when filters change.
