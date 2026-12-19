
# Import required libraries
from pathlib import Path
import pandas as pd


# Define the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]


# Define the raw Excel file path
RAW_FILE = PROJECT_ROOT / "data" / "raw" / "online_retail_II.xlsx"


# Define the Excel sheet names
SHEET_NAMES = [
    "Year 2009-2010",
    "Year 2010-2011"
]


# Create extraction function
def extract_data():

    # Check whether the Excel file exists
    if not RAW_FILE.exists():
        raise FileNotFoundError(f"Excel file not found: {RAW_FILE}")

    # Read both Excel sheets
    dataframes = []

    for sheet in SHEET_NAMES:
        df = pd.read_excel(RAW_FILE, sheet_name=sheet)
        dataframes.append(df)

    # Combine both DataFrames
    combined_df = pd.concat(dataframes, ignore_index=True)

    # Display extraction information
    print("Extraction completed successfully!")
    print("Total rows:", combined_df.shape[0])
    print("Total columns:", combined_df.shape[1])

    # Return extracted data
    return combined_df


# Execute function when this file is run directly
if __name__ == "__main__":
    df = extract_data()
