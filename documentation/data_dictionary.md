# Project data dictionary

This is a focused dictionary of the analytical fields used in the project, not an exhaustive inventory of every source column. Cleaned column names are lowercase snake_case. See the [CMS source datasets](data_sources.md) for full schemas and official definitions.

## Model structure

| Power BI table | SQLite table | Grain | Rows |
|---|---|---|---:|
| Hospitals | hospitals | One row per facility | 5,435 |
| Patient_Experience | patient_experience | Facility and survey measure/response observation | 512,209 |
| Clinical_Outcomes | clinical_outcomes | Facility and clinical measure observation | 95,740 |
| Unplanned_Visits | unplanned_visits | Facility and unplanned visit measure observation | 67,018 |

`Hospitals[facility_id]` is unique and links to the three fact tables. Fact table rows can repeat facility IDs because hospitals report multiple measures.

## Common fields

| Field | Type / representation | Meaning |
|---|---|---|
| facility_id | Text | CMS facility identifier; leading zeros retained |
| facility_name | Text | Hospital name |
| state | Text | State or territory code |
| city_town | Text | Facility city or town |
| zip_code | Text identifier | Postal code; not a quantity |
| start_date, end_date | Date (Power BI); source date text in SQLite | Measure collection period, where present |

## Hospitals

| Field | Type | Meaning |
|---|---|---|
| hospital_overall_rating | Nullable numeric | CMS overall hospital star rating, 1–5 |
| hospital_type | Text | Hospital classification |
| hospital_ownership | Text | Ownership classification |

## Patient_Experience

| Field | Type | Meaning |
|---|---|---|
| hcahps_measure_id | Text | Survey measure identifier |
| hcahps_question | Text | Survey question or category label |
| patient_survey_star_rating | Nullable numeric | Reported category star rating, 1–5 |
| number_of_completed_surveys | Count, where available | Survey count; may repeat across measures and must not be summed indiscriminately |

The dashboard selects star-rating categories using the measure identifier containing `STAR_RATING`.

## Clinical_Outcomes and Unplanned_Visits

| Field | Type | Meaning |
|---|---|---|
| measure_id | Text | CMS clinical measure identifier |
| measure_name | Text | Measure description |
| score | Nullable numeric for analyzed measures | CMS reported score; units vary by measure |
| denominator | Count where available | Measure-specific eligible cases; not used as a weight here |
| lower_estimate, higher_estimate | Nullable numeric where available | Reported estimate bounds |
| compared_to_national | Text | CMS comparison category where available |
| footnote | Text | CMS reporting or suppression explanation |

For the selected mortality and readmission rate measures, `score` is in percentage points (e.g. 4.4 means 4.4%). DAX divides by 100 for percentage display. Other measure scores may have different units and are not pooled into these rate calculations.

## Dashboard metrics

| Metric | Definition |
|---|---|
| Total Hospitals | Count of hospital dimension rows |
| Rated Hospitals | Count of nonblank overall ratings |
| Rating Coverage | Rated Hospitals / Total Hospitals |
| Average Hospital Rating | Mean of nonblank overall ratings |
| High Performing Hospitals | Count of hospitals rated at least 4 stars |
| High Performing Percentage | High Performing Hospitals / Rated Hospitals |
| Average Patient Experience Rating | Mean of nonblank survey star ratings in the selected category/context |
| Average Hospital Mortality Rate | Mean score for `Hybrid_HWM` divided by 100 |
| Mortality Reporting Hospitals | Distinct facilities with nonblank `Hybrid_HWM` scores |
| Average Hospital Readmission Rate | Mean score for `Hybrid_HWR` divided by 100 |
| Readmission Reporting Hospitals | Distinct facilities with nonblank `Hybrid_HWR` scores |
| Average Condition Mortality Rate | Mean score divided by 100, limited by the visual to `MORT_30_` measures |
| Average Condition Readmission Rate | Mean score divided by 100, limited by the visual to the six selected `READM_30_` measures |
| Rating Font Color | Conditional formatting based on the selected overall rating: 1–2 red, 3 amber, 4–5 teal, blank neutral |

## Missing values and aggregation

Source placeholders such as Not Available and Not Applicable are treated as missing. Blank rates and ratings do not mean zero. Clinical averages give equal weight to each reported hospital score within the selected measure and period; they are not patient-weighted national rates. The final validation query checks reporting dates, score counts, distinct facilities and average scores.
