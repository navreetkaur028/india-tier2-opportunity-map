# AI verification log

## Guided reply claim checks

All comparisons use committed results and the exact guided reply in agent/run_1.md.

| Claim from guided reply | File and checked value | Verdict |
|---|---|---|
| 107 eligible districts from 234 clean joined records | outputs/part_a_results.txt: districts_Tier_2 = 107; rows_after_dropping_zero_population = 234 | supported |
| Income and internet use correlate at 0.8077 | outputs/part_b_results.txt: corr_internet_income = 0.8077 | supported |
| Jainagar, ID 1225, ranks first with score 1.9207 | outputs/part_c_results.txt: rank_1_district_id = 1225; rank_1_score = 1.9207; outputs/part_c_top10.csv: Jainagar | supported |
| All ten rows, including ranking, IDs, names, states and scores, match the computed shortlist | outputs/part_c_top10.csv: each of the ten rows in order matches the reply exactly to four decimals | supported |
| The shortlist spans 5 states; rank 11 scores 0.7915 | outputs/part_c_results.txt: top10_states_distinct = 5; rank_11_score = 0.7915 | supported |
| Growth, literacy and digital alternatives retain 9, 9 and 7 base districts respectively | outputs/part_c_results.txt: overlap_with_base_growth = 9; overlap_with_base_literacy = 9; overlap_with_base_digital = 7 | supported |
| Six districts remain stable across the four tested weight sets | outputs/part_c_results.txt: stable_in_all_four_count = 6; stable_in_all_four_ids = 1123; 1130; 1146; 1148; 1150; 1225 | supported |
| Bhaur, Lakpally, Laknagar and Ramwada are borderline | outputs/part_c_top10.csv IDs 1210, 1125, 1142, 1167 are absent from stable_in_all_four_ids in outputs/part_c_results.txt | supported |
| 10 economy-only unmatched records and 14 internet blanks | outputs/part_a_results.txt: economy_only_rows = 10; blank_internet = 14 | supported |

## Defects and limitations identified

1. The baseline assumed Punjab as the target geography and proposed real districts such as Patiala and Bathinda. That is unsupported for the assignment because the eligible pool contains synthetic districts across 12 states (state_count_tier2 in outputs/part_b_results.txt) and the actual shortlist spans five states (top10_states_distinct in outputs/part_c_results.txt). The illustrative list cannot substitute for the computed shortlist.
2. The baseline suggested that Patiala and Bathinda are relatively weight-robust based on commercial catchments, highways and institutional demand. These indicators and districts are not supported by the supplied scoring outputs. The actual stability analysis uses growth, literacy and internet adoption under four pinned weighting scenarios; therefore this suggested robustness cannot be verified from our data.
3. The guided reply showed no numerical or methodological defect in the checked claims. I compared each of its ten table rows (rank, ID, district, state, four-decimal score) to the committed CSV and compared stability labels, sensitivity counts, correlation and cleaning counts to the results files. It correctly limited stability to the tested scenarios, avoided causal claims and made no unsupported prediction of sales or launch readiness. The statement that no district is confirmed safe under every reasonable weighting is an appropriate limitation, not an error.

## Baseline versus guided comparison

The baseline acknowledged missing data but supplied an illustrative Punjab-specific example without project-grounded rankings.
The grounding pack enabled Gemini to report all ten computed districts exactly, identify the six stable candidates and explain the scope of sensitivity analysis.
Grounding did not turn synthetic observations into real market evidence, establish causation or remove the need for human review before launch.
