
from pathlib import Path


def save_processed_data(df_clean, df_sales, product_merchandise):

    # 1. Define project paths
    PROJECT_ROOT = Path(__file__).resolve().parents[1]
    PROCESSED_FOLDER = PROJECT_ROOT / "data" / "processed"

    # 2. Create processed folder if it doesn't exist
    PROCESSED_FOLDER.mkdir(parents=True, exist_ok=True)

    # 3. Save cleaned dataset
    cleaned_path = PROCESSED_FOLDER / "retail_cleaned.csv"
    df_clean.to_csv(cleaned_path, index=False)

    # 4. Save positive-price sales dataset
    sales_path = PROCESSED_FOLDER / "retail_sales.csv"
    df_sales.to_csv(sales_path, index=False)

    # 5. Save physical merchandise dataset
    merchandise_path = PROCESSED_FOLDER / "retail_merchandise.csv"
    product_merchandise.to_csv(merchandise_path, index=False)

    # 6. Display saving information
    print("\nProcessed datasets saved successfully!")

    print("\nSaved files:")
    print(f"1. retail_cleaned.csv       | Records: {len(df_clean):,}")
    print(f"2. retail_sales.csv        | Records: {len(df_sales):,}")
    print(f"3. retail_merchandise.csv  | Records: {len(product_merchandise):,}")

    print(f"\nLocation: {PROCESSED_FOLDER}")
