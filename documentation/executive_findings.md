# US Healthcare Performance Intelligence
## Executive Findings Report
**Prepared by:** Anthony Cone  
**Data source:** Centers for Medicare & Medicaid Services (CMS)

## 1. Executive Summary

This project evaluates hospital quality, patient experience, mortality and readmissions using 680,402 records across four public CMS datasets. The analysis covers 5,435 hospital facilities and combines Python, SQLite, SQL, DAX and Power BI to deliver an interactive national and regional performance reporting solution.

Among hospitals with an available overall rating, the mean rating was 3.21 out of 5, and 41.95% received four or five stars. Patient recommendations and cleanliness had the highest mean patient experience ratings among the displayed categories, while communication about medicines had the lowest. Hospital wide clinical measures showed an average reported mortality score of 4.04% and an average reported readmission score of 16.17%.

## 2. Methodology

The four CMS datasets cover hospital general information, HCAHPS patient experience, complications and deaths, and unplanned hospital visits. Python was used to explore the data, standardize column names and clean missing values. All records were retained, and unavailable numeric scores were represented as null values rather than zero.

The cleaned data was loaded into SQLite for analytical queries and then modeled in Power BI using facility identifiers to connect hospital information with the three clinical and patient experience datasets. DAX measures, interactive state filters, a geographic visualization and a hospital explorer support regional and facility level analysis.

The 16 displayed clinical summary metrics (four cards and twelve condition values) were reconciled with SQLite results at the displayed precision. Report filters and reset controls were also tested.

## 3. Key Findings

### Hospital Quality and Rating Coverage

| Metric | Result |
|---|---:|
| Total hospital facilities | 5,435 |
| Facilities with an overall rating | 3,166 |
| Rating coverage | 58.25% |
| Average overall hospital rating | 3.21 / 5 |
| Facilities with four or five stars | 1,328 |
| High performing share of rated facilities | 41.95% |

A total of 2,269 facilities lack an overall rating. The missing ratings limit the representativeness of comparisons and should not be interpreted as poor performance.

### Patient Experience

| Category | Average star rating |
|---|---:|
| Recommendation of hospital | 3.65 |
| Cleanliness | 3.56 |
| Nurse communication | 3.42 |
| Staff responsiveness | 3.04 |
| Care coordination | 2.98 |
| Restfulness of environment | 2.88 |
| Communication about medicines | 2.77 |

Communication about medicines was the lowest rated displayed category, 0.88 stars below hospital recommendation. This identifies a potential opportunity for further investigation into patient education and medication communication practices.

### Clinical Outcomes

| Hospital wide metric | Result | Reporting facilities |
|---|---:|---:|
| Mean mortality score | 4.04% | 4,245 |
| Mean readmission score | 16.17% | 4,308 |

| Condition | Mean mortality score |
|---|---:|
| Pneumonia | 15.32% |
| Stroke | 12.14% |
| Heart attack | 11.83% |
| Heart failure | 11.07% |
| COPD | 8.60% |
| CABG surgery | 2.44% |

| Condition | Mean readmission score |
|---|---:|
| Heart failure | 21.38% |
| COPD | 19.90% |
| Pneumonia | 17.34% |
| Heart attack | 14.39% |
| CABG surgery | 11.06% |
| Hip or knee replacement | 5.83% |

Pneumonia had the highest mean mortality score among the six displayed condition measures. Heart failure had the highest mean readmission score among the six displayed readmission measures. These observations identify areas for additional condition specific analysis, rather than establishing that care quality is worse for one condition than another.

## 4. Recommendations

1. Investigate medication communication through facility level patient experience results and evaluate opportunities to improve patient education.
2. Examine heart failure and COPD readmissions using appropriate condition specific benchmarks, reporting volumes and facility comparisons before prioritizing interventions.
3. Include rating coverage and reporting facility counts in performance reviews to make differences in data availability transparent.
4. Use regional and facility level filters to identify potential outliers, then investigate those findings with relevant clinical context and uncertainty measures.

## 5. Analytical Limitations

- Clinical percentages are unweighted averages of available hospital scores, not patient weighted national rates.
- Patient experience and hospital rating averages are based on available reported ratings, not all facilities or individual patient responses.
- Missing scores are excluded from averages and are not treated as zero. Missingness may affect representativeness.
- The hospital wide mortality and readmission measures cover July 1, 2024 through June 30, 2025. Most displayed condition specific mortality measures cover July 1, 2022 through June 30, 2025; stroke mortality and the six displayed condition specific readmission measures cover July 1, 2023 through June 30, 2025.
- Different conditions and measures may involve different patient populations, eligibility criteria and reporting periods. Raw differences do not establish relative care quality or causation.
- This is a descriptive portfolio analysis, not a clinical recommendation, causal study or definitive hospital ranking.

## 6. Conclusion

The project demonstrates an end to end analytical workflow, from raw public healthcare data through data preparation, relational modeling, SQL validation and interactive business intelligence reporting. Its two Power BI pages provide a foundation for exploring hospital quality, patient experience and clinical outcomes while making reporting coverage and interpretation limitations explicit.
