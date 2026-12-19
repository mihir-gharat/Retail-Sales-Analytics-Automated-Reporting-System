
from pathlib import Path
import pandas as pd

from src.database import engine


# Define project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROCESSED_FOLDER = PROJECT_ROOT / "data" / "processed"


def load_csv_to_mysql(file_name, table_name):

    # 1. Define CSV file path
    file_path = PROCESSED_FOLDER / file_name

    # 2. Check whether the file exists
    if not file_path.exists():
        raise FileNotFoundError(f"CSV file not found: {file_path}")

    if file_path.stat().st_size == 0:
        raise ValueError(f"CSV file is empty: {file_path}")

    print(f"\nLoading {file_name} into {table_name}...")

    total_rows = 0
    first_chunk = True

    try:
        # 3. Read CSV in chunks
        for chunk in pd.read_csv(
            file_path,
            chunksize=10000,
            parse_dates=["InvoiceDate"]
        ):

            # 4. Load each chunk into MySQL
            chunk.to_sql(
                name=table_name,
                con=engine,
                if_exists="replace" if first_chunk else "append",
                index=False,
                chunksize=1000
            )

            total_rows += len(chunk)
            first_chunk = False

        # 5. Handle empty datasets
        if first_chunk:
            raise ValueError(f"No records found in CSV file: {file_name}")

        print(f"Successfully loaded {total_rows:,} records into {table_name}.")

    except Exception as error:
        print(f"Failed to load {file_name} into {table_name}.")
        raise error
