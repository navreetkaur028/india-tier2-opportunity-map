# Part B — Findings

1. Tamil Nadu leads average population growth at 15.7766%, and Tamil Nadu leads average literacy at 81.8444%. Kerala leads internet use at 46.9667%. No state leads every criterion.
2. Internet use and per-capita income have a Pearson correlation of 0.8077, exceeding the absolute 0.70 threshold. I exclude income from the weighted score and retain it as a purchasing-power guardrail. Weighting both would give overlapping digital and economic characteristics disproportionate influence.
3. Growth and internet use have a correlation of -0.0237, close to zero. Growth and literacy also have a weak relationship (0.1664). Growth therefore contributes relatively distinct information. Literacy and internet use show a moderate positive correlation (0.4018) below the threshold, so both remain useful. Low correlation does not establish statistical independence.
4. Urbanisation could be a lurking variable because urban districts may offer better educational access and internet infrastructure. Correlation alone does not establish that literacy causes internet adoption.
5. District averages mask variation in purchasing power, channel access and consumer preferences within each district. Actual shoppers for the brand may differ from the overall district population.

Source: outputs/part_b_results.txt, outputs/part_b_state_table.csv and outputs/part_b_correlation.csv.
