# US Healthcare Performance Analytics

An end-to-end healthcare analytics portfolio project using public hospital-level data from the Centers for Medicare & Medicaid Services (CMS). Built by Anthony Cone to explore hospital quality, patient experience, mortality and readmissions across the United States using Python, SQLite, SQL and Power BI.

## Project at a glance

| Metric | Result |
|---|---:|
| CMS source records | 680,402 |
| Hospitals in general information dataset | 5,435 |
| Hospitals with overall star ratings | 3,166 |
| Rating coverage | 58.25% |
| Average hospital rating | 3.21 / 5 |
| Hospitals rated 4 or 5 stars | 1,328 (41.95% of rated hospitals) |
| Average hospital-wide mortality score | 4.04% |
| Average hospital-wide readmission score | 16.17% |

Records are hospital-level observations and measure rows, not individual patients. All figures refer to the project snapshot, not necessarily the latest CMS release.

## Dashboard previews

### National Overview

![National Overview dashboard](images/national_overview.png)

Explore hospital quality by state using an interactive choropleth map, six summary cards, patient experience categories, a state slicer and a reset button.

### Clinical Performance

![Clinical Performance dashboard](images/clinical_performance.png)

Explore hospital-wide outcome scores, reporting hospital counts, condition-specific mortality and readmission scores, and a hospital-level comparison table with conditional rating colors and interactive state filtering.

### Data model

![Power BI data model](images/data_model.png)

The Hospitals table is the central dimension, linked by `facility_id` to Patient_Experience, Clinical_Outcomes and Unplanned_Visits using one-to-many relationships and single-direction filtering.

## Selected findings

- Hospital recommendation had the highest average patient experience star rating among the displayed categories (3.65), while communication about medicines had the lowest (2.77).
- Pneumonia had the highest displayed average condition-specific mortality score (15.32%); heart failure had the highest displayed average condition-specific readmission score (21.38%). These comparisons describe different clinical measures, not a ranking of care quality or a causal relationship.
- Hospital-wide mortality scores were available for 4,245 hospitals and readmission scores for 4,308 hospitals.
- All 16 clinical summary values (14 average scores and two reporting-hospital counts) matched the corresponding SQLite results at displayed precision.

For interpretation, recommendations and limitations, see the [executive findings report](documentation/executive_findings.md).

## Technical workflow

1. Acquire four public CMS CSV datasets (680,402 rows combined).
2. Explore schemas, missing values and record counts with Python and pandas.
3. Check duplicates, facility identifiers and cross-table matching.
4. Standardize column names, clean missing-value placeholders and convert selected numeric fields while preserving facility IDs as text.
5. Load cleaned data into SQLite and index facility identifiers.
6. Analyze hospital quality, patient experience, mortality and readmission measures using SQL.
7. Build a relational Power BI model, DAX measures and two interactive report pages.
8. Compare clinical dashboard metrics with independent SQL calculations and test filters and reset buttons.

## Data and documentation

| Dataset | Rows |
|---|---:|
| Hospital General Information | 5,435 |
| Patient Survey (HCAHPS) | 512,209 |
| Complications and Deaths | 95,740 |
| Unplanned Hospital Visits | 67,018 |
| **Total** | **680,402** |

- [Data sources and reporting periods](documentation/data_sources.md)
- [Project data dictionary and metric definitions](documentation/data_dictionary.md)
- [Executive findings](documentation/executive_findings.md)
- [Python scripts](python/)
- [SQL queries](sql/)

## Reproduce the analysis

Install Python and pandas (`python -m pip install -r requirements.txt`). Obtain the original CSVs from the [CMS sources](documentation/data_sources.md) and place them in `data/` using the filenames listed there. Run these scripts from the project root, checking their input paths against your local folder structure:

```bash
python python/01_data_exploration.py
python python/02_data_quality.py
python python/03_data_cleaning.py
python python/04_create_database.py
```

Open the generated `sql/healthcare.db` in DB Browser for SQLite (or another SQLite client), then execute the numbered SQL queries in `sql/`. The `data/cleaned/` directory and database are generated locally and may be excluded from the published repository to keep it small. CMS updates its datasets periodically; a newer release may produce different results.

If the Power BI Desktop report is included in `dashboard/` or provided separately, open it and update the CSV source paths in Power Query before refreshing. The screenshots above provide a preview without Power BI.

## Limitations

- Clinical rates are unweighted averages of hospital-level CMS scores, not rates computed from pooled patient-level records.
- Reporting periods vary across clinical measures. Missing scores are excluded from averages rather than imputed as zero.
- Star-rating coverage varies by geography. High-performing percentage uses rated hospitals as its denominator.
- Condition-specific measures cover different patient populations and should not be used alone to rank hospital quality.
- Data cleaning and dashboard validation were performed on the project snapshot; no causal inference or individual patient prediction is claimed.

## Author

**Anthony Cone** | [Portfolio](https://anthonycone.github.io/) | [GitHub](https://github.com/AnthonyCone)
