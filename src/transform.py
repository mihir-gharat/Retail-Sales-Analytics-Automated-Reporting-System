
import pandas as pd
import re


# Centralized StockCode classification
STOCKCODE_CLASSIFICATION = {
    "POST": "Service",
    "DOT": "Service",

    "B": "Accounting Adjustment",
    "ADJUST": "Accounting Adjustment",
    "M": "Accounting Adjustment",
    "ADJUST2": "Accounting Adjustment",

    "D": "Discount",
    "S": "Sample",

    "AMAZONFEE": "Fee / Commission",
    "CRUK": "Fee / Commission",
    "BANK CHARGES": "Fee / Commission",

    "DCGSSGIRL": "Merchandise",
    "DCGSSBOY": "Merchandise",
    "PADS": "Merchandise"
}


def transform_data(df):

    df_clean = df.copy()

    print("\nStarting data transformation...")

    # 1. Standardize product descriptions
    operational_keywords = (
        r"damag|found|sold as|wrongly|unsaleable|destroyed|"
        r"missing|marked|coded|broken"
    )

    valid_descriptions = df_clean[
        ~df_clean["Description"].str.contains(
            operational_keywords,
            case=False,
            na=False
        )
    ]

    standard_description_map = (
        valid_descriptions
        .groupby("StockCode")["Description"]
        .agg(lambda x: x.mode().iloc[0] if not x.mode().empty else x.iloc[0])
    )

    df_clean["Standard_Description"] = (
        df_clean["StockCode"].map(standard_description_map)
        .fillna(df_clean["Description"])
    )

    # 2. Add sales amount
    df_clean["Sales_Amount"] = (
        df_clean["Quantity"] * df_clean["Price"]
    )

    # 3. Add date-related columns
    df_clean["Invoice_Year"] = df_clean["InvoiceDate"].dt.year
    df_clean["Invoice_Month"] = df_clean["InvoiceDate"].dt.to_period("M").astype(str)
    df_clean["Day_Name"] = df_clean["InvoiceDate"].dt.day_name()
    df_clean["Invoice_Hour"] = df_clean["InvoiceDate"].dt.hour

    df_clean["Day_Type"] = df_clean["Day_Name"].apply(
        lambda x: "Weekend" if x in ["Saturday", "Sunday"] else "Weekday"
    )

    # 4. Classify StockCodes
    classification_code = (
    df_clean["StockCode"]
    .astype(str)
    .str.strip()
    .str.upper()
)
    df_clean["Product_Type"] = (
    classification_code
    .map(STOCKCODE_CLASSIFICATION)
    .fillna("Merchandise")
)

    # 5. Create positive-price sales dataset
    df_sales = df_clean[
        df_clean["Price"] > 0
    ].copy()

    # 6. Create physical merchandise dataset
    product_merchandise = df_sales[
        df_sales["Product_Type"] == "Merchandise"
    ].copy()

    print("\nTransformation completed!")

    print("Original records:", len(df))
    print("Transformed records:", len(df_clean))
    print("Positive-price records:", len(df_sales))
    print("Merchandise records:", len(product_merchandise))

    print("\nProduct classification:")
    print(df_clean["Product_Type"].value_counts())

    return df_clean, df_sales, product_merchandise
