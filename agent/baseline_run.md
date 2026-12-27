# Baseline run — Gemini

## Exact user message

Which ten Tier-2 districts should the brand shortlist for launch, and which of them are safe under any reasonable weighting?

## Assistant reply (verbatim)

Because your prompt does not specify the **brand category**, **price positioning**, **channel model** (D2C vs. retail/franchising vs. B2B), or **state/country** (and I do not have an internal scoring table or dataset from your organization), I cannot verify a mathematically "weight-invariant" list for your specific launch. In multi-criteria site selection, no district is strictly safe under *every* conceivable weighting—for example, extreme weights on low rent or zero competition can invert a shortlist—so "safe under any reasonable weighting" means **robust across balanced, interior-point weights** (demand, purchasing power, logistics/distribution reach, competition, and execution risk).



### How to Frame a Reasonable Shortlist (Punjab / North India Context)

Assuming a consumer-facing expansion anchored around **Punjab** (which has 23 districts and strong retail/remittance dynamics, though note that **Ludhiana**, **Amritsar**, and **Jalandhar** are often treated as Tier-1/upper-tier commercial anchors in retail frameworks rather than pure Tier-2 districts):



1. **Candidate 10-district shortlist (illustrative, category-agnostic starting set):**
   - **Core high-readiness nodes:** Patiala, Bathinda, SAS Nagar (Mohali) periphery/adjacent growth belts, Hoshiarpur, Gurdaspur.
   - **Secondary/corridor nodes:** Rupnagar (Ropar), Sangrur, Moga, Pathankot, Fazilka (or Kapurthala, depending on highway/rail proximity).
   - *Note on classification:* Depending on your rubric, Ludhiana, Amritsar, and Jalandhar may sit above your Tier-2 cutoff—exclude them if your mandate strictly requires sub-metro/Tier-2 economics.
2. **Which ones tend to be most "weight-robust" under reasonable trade-offs:**
   - Districts combining **anchor urban catchment + highway/institutional demand** (for instance, **Patiala** and **Bathinda** in regional retail/property summaries) usually survive moderate shifts between *demand*, *unit economics*, and *supply-chain* weights better than single-driver districts (purely agricultural, border-exposed, or tourism-skewed).
   - **Fragile districts** are those that only win under corner weights—e.g., high-growth suburbs if you over-weight *speed/CAC* while ignoring *rent/competition*, or low-cost outlying districts if you over-weight *fixed cost* while ignoring *repeat velocity*.

### Decision Check Before Locking the 10

To turn this into an auditable shortlist and run a real sensitivity test (e.g., Monte Carlo or extreme-point weight sweeps):



- **Category & ticket size:** FMCG/QSR, apparel, electronics, healthcare, or B2B?
- **Geography & tier rule:** Punjab-only or pan-India, and which city-tier definition governs exclusions?
- **Scoring matrix:** Your exact criteria, raw district scores, and allowable weight bounds (if you have a spreadsheet or rubric, paste or share it).

Would you like to share your brand category and weighting criteria so I can build a sensitivity-tested shortlist and scoring table?
