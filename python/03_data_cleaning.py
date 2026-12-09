import pandas as pd
from pathlib import Path

data_folder = Path(__file__).resolve().parent.parent / "data"
cleaned_folder = data_folder / "cleaned"

cleaned_folder.mkdir(exist_ok=True)

numeric_columns = [
    "hospital_overall_rating",
    "patient_survey_star_rating",
    "hcahps_answer_percent",
    "hcahps_linear_mean_value",
    "number_of_completed_surveys",
    "survey_response_rate_percent",
    "score",
    "denominator",
    "lower_estimate",
    "higher_estimate",
    "number_of_patients",
    "number_of_patients_returned"
]

for file in sorted(data_folder.glob("*.csv")):

    df = pd.read_csv(
        file,
        dtype=str,
        na_values=["Not Available", "Not Applicable"]
    )

    # Standardize column names
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(r"[^a-z0-9]+", "_", regex=True)
        .str.strip("_")
    )

    # Remove unnecessary whitespace
    for column in df.columns:
        df[column] = df[column].str.strip()

    # Convert numerical columns
    for column in numeric_columns:
        if column in df.columns:
            converted = pd.to_numeric(df[column], errors="coerce")

            invalid = df[column].notna() & converted.isna()

            if invalid.any():
                print(f"Non-numeric values in {column}:")
                print(df.loc[invalid, column].unique())
                df[column + "_raw"] = df[column]

            df[column] = converted

    # Save cleaned dataset
    output_file = cleaned_folder / file.name
    df.to_csv(output_file, index=False)

    print(f"\nCleaned: {file.name}")
    print(f"Rows preserved: {len(df):,}")

print("\nData cleaning complete.")