import pandas as pd
from pathlib import Path

from src.database import engine


# Output folder for SQL analysis results
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RESULTS_FOLDER = PROJECT_ROOT / "reports" / "SQL results"

RESULTS_FOLDER.mkdir(parents=True, exist_ok=True)
# ============================================================
# RETAIL SALES ANALYTICS & AUTOMATED REPORTING SYSTEM
# MODULE: SQL BUSINESS ANALYSIS
# PURPOSE: Execute all 30 business investigations
# ============================================================


analysis_results = {

    # ========================================================
    # SECTION 1: OVERALL BUSINESS PERFORMANCE (Q1-Q4)
    # ========================================================

    "Q1": """
        SELECT
            ROUND(SUM(Sales_Amount), 2) AS `Total Sales`
        FROM retail_sales;
    """,

    "Q2": """
        SELECT
            Country,
            ROUND(SUM(Sales_Amount), 2) AS `Total Sales`
        FROM retail_sales
        GROUP BY Country;
    """,

    "Q3": """
        SELECT
            Country,
            ROUND(SUM(Sales_Amount), 2) AS `Total Sales`
        FROM retail_sales
        GROUP BY Country
        ORDER BY `Total Sales` DESC
        LIMIT 5;
    """,

    "Q4": """
        SELECT
            COUNT(DISTINCT Invoice) AS `Unique Transactions`,
            Country,
            ROUND(SUM(Sales_Amount), 2) AS `Total Sales`
        FROM retail_sales
        GROUP BY Country
        ORDER BY `Total Sales` DESC;
    """,


    # ========================================================
    # SECTION 2: SALES TRENDS & SEASONALITY (Q5-Q10)
    # ========================================================

    "Q5": """
        SELECT
            Invoice_Month,
            ROUND(SUM(Sales_Amount), 2) AS `Sales`
        FROM retail_sales
        GROUP BY Invoice_Month
        ORDER BY Invoice_Month;
    """,

    "Q6": """
        SELECT
            MONTH(InvoiceDate) AS Month_Number,

            ROUND(
                SUM(
                    CASE
                        WHEN YEAR(InvoiceDate) = 2010
                        THEN Sales_Amount
                        ELSE 0
                    END
                ), 2
            ) AS Revenue_2010,

            ROUND(
                SUM(
                    CASE
                        WHEN YEAR(InvoiceDate) = 2011
                        THEN Sales_Amount
                        ELSE 0
                    END
                ), 2
            ) AS Revenue_2011,

            ROUND(
                (
                    SUM(
                        CASE
                            WHEN YEAR(InvoiceDate) = 2011
                            THEN Sales_Amount
                            ELSE 0
                        END
                    )
                    -
                    SUM(
                        CASE
                            WHEN YEAR(InvoiceDate) = 2010
                            THEN Sales_Amount
                            ELSE 0
                        END
                    )
                )
                /
                NULLIF(
                    SUM(
                        CASE
                            WHEN YEAR(InvoiceDate) = 2010
                            THEN Sales_Amount
                            ELSE 0
                        END
                    ), 0
                ) * 100,
                2
            ) AS Growth_Percentage

        FROM retail_sales

        WHERE YEAR(InvoiceDate) IN (2010, 2011)
          AND MONTH(InvoiceDate) BETWEEN 1 AND 11

        GROUP BY MONTH(InvoiceDate)
        ORDER BY MONTH(InvoiceDate);
    """,

    "Q7": """
        SELECT
            Invoice_Month,
            COUNT(DISTINCT Invoice) AS `Invoice Count`
        FROM retail_sales
        GROUP BY Invoice_Month
        ORDER BY Invoice_Month;
    """,

    "Q8": """
        SELECT
            Invoice_Month,
            ROUND(SUM(Sales_Amount), 2) AS Total_Revenue,
            COUNT(DISTINCT Invoice) AS Unique_Invoices,
            ROUND(
                SUM(Sales_Amount) / COUNT(DISTINCT Invoice),
                2
            ) AS Revenue_Per_Invoice
        FROM retail_sales
        GROUP BY Invoice_Month
        ORDER BY Invoice_Month;
    """,

    "Q9": """
        SELECT
            'Highest Revenue Day' AS Result_Type,
            Day_Name,
            Revenue
        FROM (
            SELECT
                Day_Name,
                ROUND(SUM(Sales_Amount), 2) AS Revenue
            FROM retail_sales
            GROUP BY Day_Name
            ORDER BY Revenue DESC
            LIMIT 1
        ) AS highest_day

        UNION ALL

        SELECT
            'Lowest Revenue Day' AS Result_Type,
            Day_Name,
            Revenue
        FROM (
            SELECT
                Day_Name,
                ROUND(SUM(Sales_Amount), 2) AS Revenue
            FROM retail_sales
            GROUP BY Day_Name
            ORDER BY Revenue ASC
            LIMIT 1
        ) AS lowest_day;
    """,

    "Q10": """
        SELECT
            Invoice_Year,
            QUARTER(InvoiceDate) AS `Quarter`,
            ROUND(SUM(Sales_Amount), 2) AS `Sales`
        FROM retail_sales
        GROUP BY Invoice_Year, `Quarter`
        ORDER BY Invoice_Year, `Quarter`;
    """,


    # ========================================================
    # SECTION 3: PRODUCT PERFORMANCE (Q11-Q15)
    # ========================================================

    "Q11": """
        SELECT
            Standard_Description,
            ROUND(SUM(Sales_Amount)) AS `Sales`
        FROM retail_merchandise
        GROUP BY Standard_Description
        ORDER BY `Sales` DESC
        LIMIT 10;
    """,

    "Q12": """
        SELECT
            Standard_Description,
            SUM(Quantity) AS `Quantity`
        FROM retail_merchandise
        GROUP BY Standard_Description
        ORDER BY SUM(Quantity) DESC
        LIMIT 10;
    """,

    "Q13": """
        SELECT
            Standard_Description,
            SUM(Sales_Amount) / NULLIF(SUM(Quantity), 0)
                AS Revenue_per_Unit
        FROM retail_merchandise
        GROUP BY Standard_Description
        HAVING SUM(Quantity) > 0
        ORDER BY Revenue_per_Unit DESC
        LIMIT 1;
    """,

    "Q14": """
        SELECT
            StockCode,
            Standard_Description,
            COUNT(DISTINCT Invoice) AS Unique_Invoices,
            SUM(Quantity) AS Total_Quantity
        FROM retail_merchandise
        WHERE Quantity > 0
        GROUP BY StockCode, Standard_Description
        ORDER BY Unique_Invoices DESC
        LIMIT 10;
    """,

    "Q15": """
        SELECT
            StockCode,
            Standard_Description,
            COUNT(DISTINCT Invoice_Month) AS Active_Months,
            SUM(Quantity) AS Total_Quantity,
            ROUND(SUM(Sales_Amount), 2) AS Sales
        FROM retail_merchandise
        WHERE Quantity > 0
        GROUP BY StockCode, Standard_Description
        ORDER BY Active_Months DESC
        LIMIT 10;
    """,


    # ========================================================
    # SECTION 4: COUNTRY & MARKET ANALYSIS (Q16-Q19)
    # ========================================================

    "Q16": """
        SELECT
            Country,
            SUM(Sales_Amount) AS Sales,
            SUM(Quantity) AS Quantities,
            COUNT(DISTINCT Invoice) AS Total_Invoices
        FROM retail_merchandise
        GROUP BY Country
        ORDER BY Sales DESC
        LIMIT 10;
    """,

    "Q17": """
        SELECT
            Country,
            SUM(Sales_Amount) AS Sales,
            ROUND(
                SUM(Sales_Amount) / COUNT(DISTINCT Invoice),
                2
            ) AS Avg_Revenue_per_invoice,
            SUM(Quantity) AS Quantities
        FROM retail_merchandise
        GROUP BY Country
        ORDER BY Avg_Revenue_per_invoice DESC
        LIMIT 10;
    """,

    "Q18": """
        SELECT
            Country,
            SUM(ABS(Quantity)) AS return_quantity_count,
            ROUND(SUM(ABS(Sales_Amount))) AS `Total Return Value`,
            COUNT(DISTINCT Invoice) AS `Returns Transaction`
        FROM retail_merchandise
        WHERE Quantity < 0
        GROUP BY Country
        ORDER BY return_quantity_count DESC
        LIMIT 10;
    """,

    "Q19": """
        SELECT
            Standard_Description,
            StockCode,
            SUM(ABS(Quantity)) AS `Return Quantity Total`,
            COUNT(DISTINCT Invoice) AS `Invoice Count`,
            ROUND(SUM(ABS(Sales_Amount)), 0) AS `Negative Sales Value`
        FROM retail_merchandise
        WHERE Quantity < 0
        GROUP BY Standard_Description, StockCode
        ORDER BY `Return Quantity Total` DESC
        LIMIT 10;
    """,


    # ========================================================
    # SECTION 5: CUSTOMER ANALYSIS (Q20-Q25)
    # ========================================================

    "Q20": """
        SELECT
            `Customer ID`,
            ROUND(SUM(Sales_Amount), 0) AS `Net Revenue`
        FROM retail_sales
        WHERE `Customer ID` IS NOT NULL
        GROUP BY `Customer ID`
        ORDER BY `Net Revenue` DESC
        LIMIT 10;
    """,

    "Q21": """
        SELECT
            `Customer ID`,
            COUNT(DISTINCT Invoice) AS Total_distinct_invoice
        FROM retail_sales
        WHERE `Customer ID` IS NOT NULL
        GROUP BY `Customer ID`
        ORDER BY Total_distinct_invoice DESC
        LIMIT 10;
    """,

    "Q22": """
        SELECT
            `Customer ID`,
            ROUND(
                SUM(Sales_Amount) / COUNT(DISTINCT Invoice),
                0
            ) AS `Avg Revenue per invoice`
        FROM retail_sales
        WHERE `Customer ID` IS NOT NULL
        GROUP BY `Customer ID`
        ORDER BY `Avg Revenue per invoice` DESC
        LIMIT 10;
    """,

    "Q23": """
        SELECT
            `Customer ID`,
            ROUND(SUM(Sales_Amount), 0) AS `Net Revenue`,
            ROUND(
                SUM(Sales_Amount) /
                (SELECT SUM(Sales_Amount) FROM retail_sales) * 100,
                2
            ) AS `Revenue Contribution %`

        FROM retail_sales

        WHERE `Customer ID` IN (

            SELECT top_customers.`Customer ID`
            FROM (
                SELECT `Customer ID`
                FROM retail_sales
                WHERE `Customer ID` IS NOT NULL
                GROUP BY `Customer ID`
                ORDER BY SUM(Sales_Amount) DESC
                LIMIT 10
            ) AS top_customers

        )

        GROUP BY `Customer ID`
        ORDER BY `Net Revenue` DESC;
    """,

    "Q24": """
        SELECT
            `Customer ID`,
            COUNT(DISTINCT StockCode) AS Distinct_Products
        FROM retail_sales
        WHERE `Customer ID` IS NOT NULL
        GROUP BY `Customer ID`
        ORDER BY Distinct_Products DESC
        LIMIT 10;
    """,

    "Q25": """
        WITH customer_orders AS (
            SELECT
                `Customer ID`,
                COUNT(DISTINCT Invoice) AS `Distinct Invoices`
            FROM retail_sales
            WHERE `Customer ID` IS NOT NULL
            GROUP BY `Customer ID`
        ),

        customer_classification AS (
            SELECT
                `Customer ID`,
                `Distinct Invoices`,
                CASE
                    WHEN `Distinct Invoices` > 1
                    THEN 'Repeat_Customers'
                    ELSE 'One_Time_Customer'
                END AS Customer_Type
            FROM customer_orders
        )

        SELECT
            Customer_Type,
            COUNT(*) AS Total_Customers
        FROM customer_classification
        GROUP BY Customer_Type;
    """,


    # ========================================================
    # SECTION 6: RETURNS & BUSINESS RISKS (Q26-Q30)
    # ========================================================

    "Q26": """
        WITH Cancelled_Invoice AS (
            SELECT
                COUNT(DISTINCT CASE
                    WHEN Invoice LIKE 'C%' THEN Invoice
                END) AS Cancelled_Invoices,

                COUNT(DISTINCT Invoice) AS Total_Invoices,

                SUM(Sales_Amount) AS Total_Sales,

                SUM(CASE
                    WHEN Invoice LIKE 'C%' THEN Sales_Amount
                    ELSE 0
                END) AS Cancelled_Sales

            FROM retail_merchandise
        )

        SELECT
            Cancelled_Invoices,
            Total_Invoices,

            ROUND(
                Cancelled_Invoices / Total_Invoices * 100,
                2
            ) AS Percent_Cancelled,

            ROUND(Total_Sales, 2) AS Total_Sales,
            ROUND(Cancelled_Sales, 2) AS Cancelled_Sales

        FROM Cancelled_Invoice;
    """,

    "Q27": """
        WITH Cancellation_Activity AS (
            SELECT
                COUNT(DISTINCT CASE
                    WHEN Invoice LIKE 'C%' THEN Invoice
                END) AS Cancelled_Invoice,

                Invoice_Month,

                COUNT(DISTINCT Invoice) AS Total_Invoice,

                SUM(CASE
                    WHEN Invoice LIKE 'C%' THEN Sales_Amount
                    ELSE 0
                END) AS Cancelled_Sales

            FROM retail_merchandise
            GROUP BY Invoice_Month
        )

        SELECT
            Cancelled_Invoice,
            Invoice_Month,
            Total_Invoice,
            Cancelled_Invoice / Total_Invoice * 100
                AS Cancellation_Percentage

        FROM Cancellation_Activity
        ORDER BY Invoice_Month;
    """,

    "Q28": """
        WITH Cancellation_product AS (
            SELECT
                StockCode,

                COUNT(DISTINCT CASE
                    WHEN Invoice LIKE 'C%' THEN Invoice
                END) AS Cancelled_Invoice,

                ROUND(SUM(CASE
                    WHEN Invoice LIKE 'C%' THEN Sales_Amount
                    ELSE 0
                END), 0) AS Cancelled_Sales,

                COUNT(DISTINCT Invoice) AS Total_Invoice

            FROM retail_merchandise
            GROUP BY StockCode
        )

        SELECT
            StockCode,
            Cancelled_Invoice,
            Cancelled_Sales

        FROM Cancellation_product
        ORDER BY Cancelled_Invoice DESC
        LIMIT 10;
    """,

    "Q29": """
        WITH Cancellation_product AS (
            SELECT
                StockCode,

                COUNT(DISTINCT CASE
                    WHEN Invoice LIKE 'C%' THEN Invoice
                END) AS Cancelled_Invoice,

                ROUND(SUM(CASE
                    WHEN Invoice LIKE 'C%' THEN Sales_Amount
                    ELSE 0
                END), 0) AS Cancelled_Sales,

                COUNT(DISTINCT Invoice) AS Total_Invoice

            FROM retail_merchandise
            GROUP BY StockCode
        )

        SELECT
            StockCode,
            Cancelled_Invoice,
            Total_Invoice,
            Cancelled_Sales,

            ROUND(
                Cancelled_Invoice / Total_Invoice * 100,
                2
            ) AS Percent_cancelled

        FROM Cancellation_product
        WHERE Total_Invoice >= 50
        ORDER BY Percent_cancelled DESC
        LIMIT 10;
    """,

    "Q30": """
        WITH Cancellation_month AS (
            SELECT
                Invoice_Month,

                COUNT(DISTINCT CASE
                    WHEN Invoice LIKE 'C%' THEN Invoice
                END) AS Cancelled_Invoice,

                ROUND(SUM(CASE
                    WHEN Invoice LIKE 'C%' THEN Sales_Amount
                    ELSE 0
                END), 0) AS Sales

            FROM retail_merchandise
            GROUP BY Invoice_Month
        )

        SELECT
            Invoice_Month,
            Cancelled_Invoice,
            Sales

        FROM Cancellation_month
        ORDER BY Sales
        LIMIT 10;
    """
}


# ============================================================
# EXECUTE ALL 30 BUSINESS INVESTIGATIONS
# ============================================================

print("\n" + "=" * 65)
print("RETAIL SALES ANALYTICS - SQL BUSINESS ANALYSIS")
print("=" * 65)

successful_queries = 0
failed_queries = 0

for question, query in analysis_results.items():

    print("\n" + "-" * 65)
    print(f"RESULTS: {question}")
    print("-" * 65)

    try:
        escaped_query = query.replace("%", "%%")
        result = pd.read_sql(escaped_query, con=engine)

        output_file = RESULTS_FOLDER / f"{question.lower()}_results.csv"

        result.to_csv(output_file, index=False)

        print(f"Results saved: {output_file.name}")

        if result.empty:
            print("No records returned.")

        else:
            print(result.to_string(index=False))

        successful_queries += 1

    except Exception as error:

        print(f"ERROR while executing {question}:")
        print(error)

        failed_queries += 1


# ============================================================
# EXECUTION SUMMARY
# ============================================================

print("\n" + "=" * 65)
print("SQL ANALYSIS EXECUTION SUMMARY")
print("=" * 65)

print(f"Total Queries     : {len(analysis_results)}")
print(f"Successful Queries: {successful_queries}")
print(f"Failed Queries    : {failed_queries}")

print("=" * 65)
