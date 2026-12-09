import pandas as pd
from pathlib import Path

data_folder = Path(__file__).resolve().parent.parent / "data"

hospitals = pd.read_csv(
    data_folder / "Hospital_General_Information_2.csv",
    dtype=str
)

hospital_ids = set(hospitals["Facility ID"].dropna())

for file in sorted(data_folder.glob("*.csv")):
    df = pd.read_csv(
        file,
        dtype=str,
        na_values=["Not Available", "Not Applicable"]
    )

    print(f"\nDataset: {file.name}")
    print(f"Unique facilities: {df['Facility ID'].nunique():,}")
    print(f"Missing facility IDs: {df['Facility ID'].isna().sum():,}")

    unmatched = set(df["Facility ID"].dropna()) - hospital_ids
    print(f"Unmatched facilities: {len(unmatched):,}")

    print("\nTop 10 columns by missing values:")
    print(df.isna().sum().sort_values(ascending=False).head(10))

print("\nDuplicate hospital identifiers:")
print(hospitals["Facility ID"].duplicated().sum())