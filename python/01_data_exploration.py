import pandas as pd
from pathlib import Path

data_folder = Path(__file__).resolve().parent.parent / "data"

for file in data_folder.glob("*.csv"):
    df = pd.read_csv(file, dtype=str)

    print(f"\nDataset: {file.name}")
    print(f"Rows: {df.shape[0]:,}")
    print(f"Columns: {df.shape[1]}")
    print(f"Duplicate rows: {df.duplicated().sum():,}")
    print("Column names:")
    print(df.columns.tolist())