# Data sources and reporting periods

## Source datasets

All source datasets are published by the Centers for Medicare & Medicaid Services (CMS) through its [Provider Data Catalog — Hospitals](https://data.cms.gov/provider-data/topics/hospitals).

| Dataset | Original project filename | Rows |
|---|---|---:|
| [Hospital General Information](https://data.cms.gov/provider-data/dataset/xubh-q36u) | `Hospital_General_Information_2.csv` | 5,435 |
| [Patient survey (HCAHPS) – Hospital](https://data.cms.gov/provider-data/dataset/dgck-syfz) | `HCAHPS-Hospital.csv` | 512,209 |
| [Complications and Deaths – Hospital](https://data.cms.gov/provider-data/dataset/ynj2-r877) | `Complications_and_Deaths-Hospital.csv` | 95,740 |
| [Unplanned Hospital Visits – Hospital](https://data.cms.gov/provider-data/dataset/632h-zaca) | `Unplanned_Hospital_Visits-Hospital.csv` | 67,018 |
| **Total** | | **680,402** |

The analysis was developed in December 2026. The exact CMS download/release timestamp was not recorded in the available project notes; the links above point to maintained datasets and may serve newer data. Preserve the original local files for exact replication. The rows are provider-level records, not individual patient records.

## Clinical reporting periods verified in SQLite

| Measure IDs | Start | End |
|---|---|---|
| `Hybrid_HWM`, `Hybrid_HWR` | July 1, 2024 | June 30, 2025 |
| `MORT_30_AMI`, `MORT_30_CABG`, `MORT_30_COPD`, `MORT_30_HF`, `MORT_30_PN` | July 1, 2022 | June 30, 2025 |
| `MORT_30_STK` | July 1, 2023 | June 30, 2025 |
| `READM_30_AMI`, `READM_30_CABG`, `READM_30_COPD`, `READM_30_HF`, `READM_30_HIP_KNEE`, `READM_30_PN` | July 1, 2023 | June 30, 2025 |

The general information table is a snapshot. HCAHPS reporting dates should be read from the original rows; a single survey period was not independently verified in the available project notes.

## Methodology references

- [CMS: About hospital data](https://data.cms.gov/provider-data/topics/hospitals/about-data)
- [CMS: Patient experience (HCAHPS)](https://data.cms.gov/provider-data/topics/hospitals/hcahps)
- [CMS: Complications and deaths](https://data.cms.gov/provider-data/topics/hospitals/complications-deaths)
- [CMS: Unplanned hospital visits](https://data.cms.gov/provider-data/topics/hospitals/unplanned-hospital-visits)

CMS is the data publisher; this is an independent portfolio analysis, not a CMS product or endorsement. Refer to the source pages for measure-specific definitions, footnotes, access and applicable data terms.
