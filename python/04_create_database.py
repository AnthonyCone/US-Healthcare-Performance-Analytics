import pandas as pd
import sqlite3
from pathlib import Path

project = Path(__file__).resolve().parent.parent
data_folder = project / "data" / "cleaned"
database = project / "sql" / "healthcare.db"

tables = {
    "hospitals": "Hospital_General_Information_2.csv",
    "patient_experience": "HCAHPS-Hospital.csv",
    "clinical_outcomes": "Complications_and_Deaths-Hospital.csv",
    "unplanned_visits": "Unplanned_Hospital_Visits-Hospital.csv"
}

with sqlite3.connect(database) as conn:

    for table, filename in tables.items():

        df = pd.read_csv(
            data_folder / filename,
            low_memory=False,
            dtype={
                "facility_id": str,
                "zip_code": str,
                "telephone_number": str,
                "footnote": str,
                "patient_survey_star_rating_footnote": str,
                "hcahps_answer_percent_footnote": str,
                "number_of_completed_surveys_footnote": str,
                "survey_response_rate_percent_footnote": str
            }
        )

        df.to_sql(
            table,
            conn,
            if_exists="replace",
            index=False
        )

        print(f"Created {table}: {len(df):,} rows")

    conn.execute("""
        CREATE UNIQUE INDEX idx_hospital_id
        ON hospitals(facility_id)
    """)

    for table in tables:
        if table != "hospitals":
            conn.execute(f"""
                CREATE INDEX idx_{table}_facility
                ON {table}(facility_id)
            """)

    print("\nDatabase integrity:")
    print(conn.execute("PRAGMA integrity_check").fetchone()[0])

print("\nDatabase successfully created!")