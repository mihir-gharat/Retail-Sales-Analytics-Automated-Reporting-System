
from src.extract import extract_data
from src.transform import transform_data
from src.validate import validate_data
from src.save import save_processed_data
from src.load import load_csv_to_mysql

# Step 1: Extract
df = extract_data()

# Step 2: Transform
df_clean, df_sales, product_merchandise = transform_data(df)

# Step 3: Validate
validation_status = validate_data(
    df,
    df_clean,
    df_sales,
    product_merchandise
)

print("\nPipeline validation status:", validation_status)

# Step 4: Save and load into MySQL
if validation_status:

    print("\nStarting save and database loading...")

    save_processed_data(
        df_clean,
        df_sales,
        product_merchandise
    )

    # Step 5: Load datasets into MySQL
    load_csv_to_mysql(
        "retail_cleaned.csv",
        "retail_cleaned"
    )

    load_csv_to_mysql(
        "retail_sales.csv",
        "retail_sales"
    )

    load_csv_to_mysql(
        "retail_merchandise.csv",
        "retail_merchandise"
    )
