# Grounding pack

## Evidence from committed outputs

| Fact | Value | Source |
|---|---|---|
| Raw demographic records | 248 | outputs/part_a_results.txt |
| Duplicate rows removed | 12 | outputs/part_a_results.txt |
| Clean joined districts | 234 | outputs/part_a_results.txt |
| Tier-2 pool | 107 | outputs/part_a_results.txt |
| Economy-only unmatched records | 10 | outputs/part_a_results.txt |
| Internet blanks | 14 | outputs/part_a_results.txt |
| Highest-growth state | Tamil Nadu (15.7766%) | outputs/part_b_results.txt |
| Highest-literacy state | Tamil Nadu (81.8444%) | outputs/part_b_results.txt |
| Highest-internet state | Kerala (46.9667%) | outputs/part_b_results.txt |
| Correlation between internet and income | 0.8077 | outputs/part_b_results.txt |
| Alternative growth overlap | 9 | outputs/part_c_results.txt |
| Alternative literacy overlap | 9 | outputs/part_c_results.txt |
| Alternative digital overlap | 7 | outputs/part_c_results.txt |
| Stable across all four tested weights | 6; IDs 1123; 1130; 1146; 1148; 1150; 1225 | outputs/part_c_results.txt |
| Number of states in the shortlist | 5 | outputs/part_c_results.txt |
| Rank 11 score | 0.7915 | outputs/part_c_results.txt |

## Ranked shortlist (outputs/part_c_top10.csv and outputs/part_c_results.txt)

| rank | district_id | district | state | score | stability |
| --- | --- | --- | --- | --- | --- |
| 1 | 1225 | Jainagar | West Bengal | 1.9207 | Stable |
| 2 | 1130 | Jaigarh | Tamil Nadu | 1.5845 | Stable |
| 3 | 1150 | Surnagar | Kerala | 1.5521 | Stable |
| 4 | 1146 | Shivgarh | Kerala | 1.3984 | Stable |
| 5 | 1123 | Devora | Tamil Nadu | 1.2279 | Stable |
| 6 | 1148 | Devganj | Kerala | 1.1946 | Stable |
| 7 | 1210 | Bhaur | Odisha | 1.0724 | Borderline |
| 8 | 1125 | Lakpally | Tamil Nadu | 1.0523 | Borderline |
| 9 | 1142 | Laknagar | Kerala | 0.9229 | Borderline |
| 10 | 1167 | Ramwada | Punjab | 0.8868 | Borderline |

## Decision guidelines

- Base scores use 0.40 growth + 0.30 literacy + 0.30 internet, with each criterion expressed as a z-score across the eligible pool. Larger scores rank higher.
- Income receives no weight because of the overlap with internet adoption. Keep income as a guardrail.
- Stable membership means appearing in the top ten in all four tested weight scenarios. Prioritise stable districts for field research; keep borderline districts for additional assessment.
- Treat a score gap as a difference in model scores, not statistical significance or a guarantee of demand.
- Do not infer causation from correlations, or represent the synthetic data as official census data.

## Guardrails

Protect personal identifiable information by excluding it from cloud prompts. Do not introduce facts outside the pack. Label all rankings as synthetic and conditional. Human verification is required before use.
