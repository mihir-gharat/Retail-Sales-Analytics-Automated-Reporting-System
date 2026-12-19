
def validate_data(df_raw, df_clean, df_sales, product_merchandise):

    print("\nStarting data validation...")

    # 1. Check required columns
    required_columns = [
        "Invoice",
        "StockCode",
        "Description",
        "Quantity",
        "InvoiceDate",
        "Price",
        "Customer ID",
        "Country",
        "Standard_Description",
        "Sales_Amount",
        "Invoice_Year",
        "Invoice_Month",
        "Day_Name",
        "Invoice_Hour",
        "Day_Type",
        "Product_Type"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df_clean.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    print("Column validation passed.")

    # 2. Check record counts
    if len(df_raw) != len(df_clean):
        raise ValueError("Records were lost during transformation.")

    print("Record count validation passed.")

    # 3. Check date data type
    if not df_clean["InvoiceDate"].dtype.name.startswith("datetime64"):
        raise TypeError("InvoiceDate is not a datetime column.")

    print("Date data type validation passed.")

    # 4. Check sales calculation
    expected_sales = df_clean["Quantity"] * df_clean["Price"]

    if not (df_clean["Sales_Amount"] == expected_sales).all():
        raise ValueError("Sales calculation validation failed.")

    print("Sales calculation validation passed.")

    # 5. Check positive-price filtering
    if not (df_sales["Price"] > 0).all():
        raise ValueError("Non-positive prices found in df_sales.")

    expected_sales_count = (df_clean["Price"] > 0).sum()

    if len(df_sales) != expected_sales_count:
        raise ValueError("Positive-price dataset record count mismatch.")

    print("Positive-price validation passed.")

    # 6. Check merchandise classification
    if not (product_merchandise["Product_Type"] == "Merchandise").all():
        raise ValueError(
            "Non-merchandise records found in merchandise dataset."
        )

    print("Merchandise classification validation passed.")

    # 7. Check merchandise dataset record count
    expected_merchandise_count = (
        df_sales["Product_Type"] == "Merchandise"
    ).sum()

    if len(product_merchandise) != expected_merchandise_count:
        raise ValueError("Merchandise dataset record count mismatch.")

    print("Merchandise record count validation passed.")

    # 8. Check negative quantities were preserved
    raw_negative = (df_raw["Quantity"] < 0).sum()
    clean_negative = (df_clean["Quantity"] < 0).sum()

    if raw_negative != clean_negative:
        raise ValueError("Negative quantity records were lost.")

    print("Negative quantity validation passed.")

    print("\nAll validation checks passed!")

    return True
