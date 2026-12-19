
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# ============================================================
# RETAIL SALES ANALYTICS & AUTOMATED REPORTING SYSTEM
# MODULE: PYTHON DATA VISUALIZATION
# PURPOSE: Generate visualizations for all 30 SQL investigations
# ============================================================


# ------------------------------------------------------------
# 1. PROJECT PATHS
# ------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

RESULTS_FOLDER = PROJECT_ROOT / "reports" / "sql_results"

VISUALIZATION_FOLDER = PROJECT_ROOT / "reports" / "visualizations"

VISUALIZATION_FOLDER.mkdir(parents=True, exist_ok=True)


# ------------------------------------------------------------
# 2. COMMON FUNCTIONS
# ------------------------------------------------------------

def load_result(question):
    """Load the saved SQL result for a business question."""

    file_path = RESULTS_FOLDER / f"{question.lower()}_results.csv"

    if not file_path.exists():
        raise FileNotFoundError(f"Result file not found: {file_path}")

    df = pd.read_csv(file_path)
    df.columns = df.columns.str.strip()

    return df


def save_chart(fig, file_name):
    """Save chart as a high-resolution PNG."""

    fig.savefig(
        VISUALIZATION_FOLDER / file_name,
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)


def create_bar_chart(
    df,
    label_column,
    value_column,
    title,
    xlabel,
    file_name,
    limit=None,
    currency=False
):
    """Create a reusable horizontal bar chart."""

    data = df.copy()

    data[value_column] = pd.to_numeric(
        data[value_column],
        errors="coerce"
    )

    data = data.dropna(subset=[value_column])

    data = data.sort_values(
        value_column,
        ascending=False
    )

    if limit is not None:
        data = data.head(limit)

    data = data.sort_values(
        value_column,
        ascending=True
    )

    fig, ax = plt.subplots(figsize=(12, 7))

    bars = ax.barh(
        data[label_column].astype(str),
        data[value_column]
    )

    ax.set_title(title, fontsize=16, fontweight="bold")
    ax.set_xlabel(xlabel, fontsize=11)
    ax.set_ylabel(label_column, fontsize=11)

    ax.bar_label(
        bars,
        fmt="%.2f" if currency else "%.0f",
        padding=4,
        fontsize=8
    )

    ax.grid(axis="x", linestyle="--", alpha=0.3)
    ax.set_axisbelow(True)

    save_chart(fig, file_name)


def create_line_chart(
    df,
    x_column,
    y_column,
    title,
    ylabel,
    file_name,
    label=None
):
    """Create a reusable line chart."""

    data = df.copy()

    data[y_column] = pd.to_numeric(
        data[y_column],
        errors="coerce"
    )

    data = data.dropna(subset=[y_column])
    data = data.sort_values(x_column)

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.plot(
        data[x_column].astype(str),
        data[y_column],
        marker="o",
        linewidth=2,
        label=label
    )

    ax.set_title(title, fontsize=16, fontweight="bold")
    ax.set_xlabel(x_column)
    ax.set_ylabel(ylabel)

    ax.tick_params(axis="x", rotation=45)
    ax.grid(True, linestyle="--", alpha=0.3)

    if label:
        ax.legend()

    save_chart(fig, file_name)


def create_kpi_card(title, value, file_name, subtitle=""):

    fig, ax = plt.subplots(figsize=(9, 4))

    ax.text(
        0.5, 0.68,
        title,
        fontsize=18,
        fontweight="bold",
        ha="center"
    )

    ax.text(
        0.5, 0.40,
        value,
        fontsize=30,
        fontweight="bold",
        ha="center"
    )

    if subtitle:
        ax.text(
            0.5, 0.18,
            subtitle,
            fontsize=11,
            ha="center"
        )

    ax.axis("off")

    save_chart(fig, file_name)


# ============================================================
# SECTION 1: OVERALL BUSINESS PERFORMANCE (Q1-Q4)
# ============================================================

print("\nSECTION 1: OVERALL BUSINESS PERFORMANCE")


# Q1: Total Net Revenue - KPI Card

q1 = load_result("Q1")

total_revenue = pd.to_numeric(
    q1.iloc[0]["Total Sales"]
)

create_kpi_card(
    "TOTAL NET REVENUE",
    f"£{total_revenue:,.2f}",
    "Q1_total_revenue.png"
)


# Q2: Revenue by All Countries

q2 = load_result("Q2")

create_bar_chart(
    q2,
    "Country",
    "Total Sales",
    "Revenue by Country",
    "Total Revenue (£)",
    "Q2_revenue_by_country.png",
    currency=True
)


# Q3: Top 5 Countries by Revenue

q3 = load_result("Q3")

create_bar_chart(
    q3,
    "Country",
    "Total Sales",
    "Top 5 Countries by Revenue",
    "Total Revenue (£)",
    "Q3_top_5_countries.png",
    limit=5,
    currency=True
)


# Q4: Top 10 Countries by Transaction Count

q4 = load_result("Q4")

create_bar_chart(
    q4,
    "Country",
    "Unique Transactions",
    "Top 10 Countries by Transaction Volume",
    "Unique Transactions",
    "Q4_transactions_by_country.png",
    limit=10
)


# ============================================================
# SECTION 2: SALES TRENDS & SEASONALITY (Q5-Q10)
# ============================================================

print("\nSECTION 2: SALES TRENDS & SEASONALITY")


# Q5: Monthly Revenue Trend

q5 = load_result("Q5")

create_line_chart(
    q5,
    "Invoice_Month",
    "Sales",
    "Monthly Revenue Trend",
    "Revenue (£)",
    "Q5_monthly_revenue.png"
)


# Q6: Year-on-Year Monthly Revenue Comparison

q6 = load_result("Q6")

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(
    q6["Month_Number"],
    q6["Revenue_2010"],
    marker="o",
    label="2010"
)

ax.plot(
    q6["Month_Number"],
    q6["Revenue_2011"],
    marker="o",
    label="2011"
)

ax.set_title(
    "Monthly Revenue Comparison: 2010 vs 2011",
    fontsize=16,
    fontweight="bold"
)

ax.set_xlabel("Month Number")
ax.set_ylabel("Revenue (£)")
ax.set_xticks(range(1, 12))
ax.legend()
ax.grid(True, linestyle="--", alpha=0.3)

save_chart(fig, "Q6_yearly_revenue_comparison.png")


# Q7: Monthly Invoice Count

q7 = load_result("Q7")

create_bar_chart(
    q7,
    "Invoice_Month",
    "Invoice Count",
    "Monthly Invoice Volume",
    "Unique Invoices",
    "Q7_monthly_invoice_count.png"
)


# Q8: Average Revenue per Invoice

q8 = load_result("Q8")

create_line_chart(
    q8,
    "Invoice_Month",
    "Revenue_Per_Invoice",
    "Average Net Revenue per Invoice",
    "Revenue per Invoice (£)",
    "Q8_revenue_per_invoice.png"
)


# Q9: Highest and Lowest Revenue Weekdays

q9 = load_result("Q9")

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.bar(
    q9["Day_Name"],
    q9["Revenue"]
)

ax.set_title(
    "Highest and Lowest Revenue Weekdays",
    fontsize=16,
    fontweight="bold"
)

ax.set_xlabel("Weekday")
ax.set_ylabel("Revenue (£)")

ax.bar_label(
    bars,
    labels=[f"£{v:,.0f}" for v in q9["Revenue"]],
    padding=5,
    fontsize=10
)

ax.grid(axis="y", linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

save_chart(fig, "Q9_weekday_revenue.png")

# Q10: Quarterly Revenue Comparison

q10 = load_result("Q10")

q10["Invoice_Year"] = q10["Invoice_Year"].astype(str)
q10["Quarter"] = "Q" + q10["Quarter"].astype(str)

quarter_pivot = q10.pivot(
    index="Quarter",
    columns="Invoice_Year",
    values="Sales"
)

quarter_pivot = quarter_pivot.sort_index()

fig, ax = plt.subplots(figsize=(10, 6))

quarter_pivot.plot(
    kind="bar",
    ax=ax
)

ax.set_title(
    "Quarterly Revenue Comparison",
    fontsize=16,
    fontweight="bold"
)

ax.set_xlabel("Quarter")
ax.set_ylabel("Revenue (£)")
ax.tick_params(axis="x", rotation=0)

ax.legend(title="Year")
ax.grid(axis="y", linestyle="--", alpha=0.3)

save_chart(fig, "Q10_quarterly_revenue.png")


# ============================================================
# SECTION 3: PRODUCT PERFORMANCE (Q11-Q15)
# ============================================================

print("\nSECTION 3: PRODUCT PERFORMANCE")


# Q11: Top 10 Products by Revenue

q11 = load_result("Q11")

q11 = q11.sort_values(
    by="Sales",
    ascending=False
).head(10)

fig, ax = plt.subplots(figsize=(16, 9))

bars = ax.bar(
    q11["Standard_Description"],
    q11["Sales"]
)

ax.set_title(
    "Top 10 Products by Revenue",
    fontsize=17,
    fontweight="bold"
)

ax.set_xlabel("Product Description")
ax.set_ylabel("Revenue (£)")

ax.tick_params(
    axis="x",
    labelrotation=45,
    labelsize=9
)

plt.setp(
    ax.get_xticklabels(),
    ha="right"
)

ax.bar_label(
    bars,
    fmt="£%.0f",
    padding=3,
    fontsize=8,
    rotation=0
)

ax.grid(axis="y", linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

plt.tight_layout()

save_chart(fig, "Q11_top_products_revenue.png")

# Q12: Top 10 Products by Net Quantity

q12 = load_result("Q12")

create_bar_chart(
    q12,
    "Standard_Description",
    "Quantity",
    "Top 10 Products by Net Quantity",
    "Net Quantity",
    "Q12_top_products_quantity.png",
    limit=10
)


# Q13: Product with Highest Revenue per Net Unit

q13 = load_result("Q13")

best_product = q13.iloc[0]["Standard_Description"]

revenue_per_unit = pd.to_numeric(
    q13.iloc[0]["Revenue_per_Unit"]
)

create_kpi_card(
    "HIGHEST REVENUE PER NET UNIT",
    f"£{revenue_per_unit:,.2f}",
    "Q13_highest_revenue_per_unit.png",
    subtitle=str(best_product)
)


# Q14: Top 10 Products by Invoice Frequency

q14 = load_result("Q14")

create_bar_chart(
    q14,
    "Standard_Description",
    "Unique_Invoices",
    "Top 10 Products by Invoice Frequency",
    "Unique Invoices",
    "Q14_product_invoice_frequency.png",
    limit=10
)


# Q15: Products with Most Active Months

q15 = load_result("Q15")

create_bar_chart(
    q15,
    "Standard_Description",
    "Active_Months",
    "Top 10 Products by Active Months",
    "Number of Active Months",
    "Q15_product_active_months.png",
    limit=10
)


# ============================================================
# SECTION 4: COUNTRY & MARKET ANALYSIS (Q16-Q19)
# ============================================================

print("\nSECTION 4: COUNTRY & MARKET ANALYSIS")


# Q16: Top 10 Countries by Merchandise Revenue

q16 = load_result("Q16")

create_bar_chart(
    q16,
    "Country",
    "Sales",
    "Top 10 Countries by Merchandise Revenue",
    "Revenue (£)",
    "Q16_country_merchandise_revenue.png",
    limit=10,
    currency=True
)


# Q17: Top 10 Countries by Average Revenue per Invoice

q17 = load_result("Q17")

create_bar_chart(
    q17,
    "Country",
    "Avg_Revenue_per_invoice",
    "Top 10 Countries by Average Revenue per Invoice",
    "Average Revenue per Invoice (£)",
    "Q17_country_average_revenue.png",
    limit=10,
    currency=True
)


# Q18: Negative-Quantity Activity by Country

q18 = load_result("Q18")

create_bar_chart(
    q18,
    "Country",
    "return_quantity_count",
    "Negative-Quantity Activity by Country",
    "Absolute Negative Quantity",
    "Q18_negative_quantity_by_country.png",
    limit=10
)


# Q19: Top 10 Products by Negative Quantity

q19 = load_result("Q19")

create_bar_chart(
    q19,
    "Standard_Description",
    "Return Quantity Total",
    "Top 10 Products by Negative Quantity",
    "Absolute Negative Quantity",
    "Q19_negative_quantity_by_product.png",
    limit=10
)


# ============================================================
# SECTION 5: CUSTOMER ANALYSIS (Q20-Q25)
# ============================================================

print("\nSECTION 5: CUSTOMER ANALYSIS")


# Q20: Top 10 Customers by Net Revenue

q20 = load_result("Q20")

q20["Customer ID"] = q20["Customer ID"].astype(str)

create_bar_chart(
    q20,
    "Customer ID",
    "Net Revenue",
    "Top 10 Customers by Net Revenue",
    "Net Revenue (£)",
    "Q20_top_customers_revenue.png",
    limit=10,
    currency=True
)


# Q21: Top 10 Customers by Invoice Frequency

q21 = load_result("Q21")

q21["Customer ID"] = q21["Customer ID"].astype(str)

create_bar_chart(
    q21,
    "Customer ID",
    "Total_distinct_invoice",
    "Top 10 Customers by Invoice Frequency",
    "Distinct Invoices",
    "Q21_customer_invoice_frequency.png",
    limit=10
)


# Q22: Top 10 Customers by Average Revenue per Invoice

q22 = load_result("Q22")

q22["Customer ID"] = q22["Customer ID"].astype(str)

create_bar_chart(
    q22,
    "Customer ID",
    "Avg Revenue per invoice",
    "Top 10 Customers by Average Revenue per Invoice",
    "Average Revenue (£)",
    "Q22_customer_average_revenue.png",
    limit=10,
    currency=True
)


# Q23: Revenue Contribution of Top 10 Customers

q23 = load_result("Q23")

q23["Customer ID"] = q23["Customer ID"].astype(str)

create_bar_chart(
    q23,
    "Customer ID",
    "Revenue Contribution %",
    "Top 10 Customers: Revenue Contribution",
    "Revenue Contribution (%)",
    "Q23_customer_revenue_contribution.png",
    limit=10
)


# Q24: Top 10 Customers by Product Diversity

q24 = load_result("Q24")

q24["Customer ID"] = q24["Customer ID"].astype(str)

create_bar_chart(
    q24,
    "Customer ID",
    "Distinct_Products",
    "Top 10 Customers by Product Diversity",
    "Distinct Products Purchased",
    "Q24_customer_product_diversity.png",
    limit=10
)


# Q25: Repeat vs One-Time Customers

q25 = load_result("Q25")

fig, ax = plt.subplots(figsize=(8, 7))

ax.pie(
    q25["Total_Customers"],
    labels=q25["Customer_Type"],
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.4}
)

ax.set_title(
    "Repeat vs One-Time Customers",
    fontsize=16,
    fontweight="bold"
)

save_chart(fig, "Q25_customer_classification.png")


# ============================================================
# SECTION 6: RETURNS & BUSINESS RISKS (Q26-Q30)
# ============================================================

print("\nSECTION 6: RETURNS & BUSINESS RISKS")


# Q26: Overall Cancellation KPIs

q26 = load_result("Q26")

fig, axes = plt.subplots(2, 2, figsize=(12, 7))

kpi_values = [
    (
        "Cancellation Rate",
        f"{q26.iloc[0]['Percent_Cancelled']:.2f}%"
    ),
    (
        "Cancelled Invoices",
        f"{q26.iloc[0]['Cancelled_Invoices']:,.0f}"
    ),
    (
        "Total Invoices",
        f"{q26.iloc[0]['Total_Invoices']:,.0f}"
    ),
    (
        "Cancellation-Associated Sales",
        f"£{q26.iloc[0]['Cancelled_Sales']:,.2f}"
    )
]

for ax, (title, value) in zip(axes.flat, kpi_values):

    ax.text(
        0.5, 0.62,
        title,
        fontsize=13,
        fontweight="bold",
        ha="center"
    )

    ax.text(
        0.5, 0.35,
        value,
        fontsize=19,
        fontweight="bold",
        ha="center"
    )

    ax.axis("off")

fig.suptitle(
    "Overall Cancellation Performance",
    fontsize=17,
    fontweight="bold"
)

plt.tight_layout()

save_chart(fig, "Q26_cancellation_kpis.png")


# Q27: Monthly Cancellation Percentage

q27 = load_result("Q27")

create_line_chart(
    q27,
    "Invoice_Month",
    "Cancellation_Percentage",
    "Monthly Cancellation Percentage",
    "Cancellation Percentage (%)",
    "Q27_monthly_cancellation_percentage.png"
)


# Q28: Top 10 Products by Cancellation Count

q28 = load_result("Q28")

q28["StockCode"] = q28["StockCode"].astype(str)

create_bar_chart(
    q28,
    "StockCode",
    "Cancelled_Invoice",
    "Top 10 Products by Cancellation Count",
    "Cancelled Invoices",
    "Q28_product_cancellation_count.png",
    limit=10
)


# Q29: Top 10 Products by Cancellation Percentage

q29 = load_result("Q29")

q29["StockCode"] = q29["StockCode"].astype(str)

create_bar_chart(
    q29,
    "StockCode",
    "Percent_cancelled",
    "Top 10 Products by Cancellation Percentage",
    "Cancellation Percentage (%)",
    "Q29_product_cancellation_percentage.png",
    limit=10
)


# Q30: 10 Months with Lowest Cancellation-Associated Sales

q30 = load_result("Q30")

q30["Sales"] = pd.to_numeric(q30["Sales"])

q30 = q30.sort_values(
    by="Sales",
    ascending=True
)

fig, ax = plt.subplots(figsize=(14, 8))

bars = ax.barh(
    q30["Invoice_Month"].astype(str),
    q30["Sales"]
)

ax.set_title(
    "10 Months with Lowest Cancellation-Associated Sales",
    fontsize=16,
    fontweight="bold"
)

ax.set_xlabel("Cancellation-Associated Sales (£)")
ax.set_ylabel("Invoice Month")

ax.bar_label(
    bars,
    labels=[f"£{v:,.0f}" for v in q30["Sales"]],
    padding=8,
    fontsize=9
)

ax.tick_params(axis="y", labelsize=9)

ax.grid(axis="x", linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

plt.tight_layout()

save_chart(fig, "Q30_lowest_cancellation_sales.png")

# ============================================================
# EXECUTION COMPLETED
# ============================================================

print("\n" + "=" * 65)
print("ALL 30 SQL VISUALIZATION TASKS COMPLETED")
print("=" * 65)

print(f"\nVisualizations saved in:\n{VISUALIZATION_FOLDER}")

print("\nCheck the reports/visualizations folder.")

print("=" * 65)
