import pandas as pd
import matplotlib.pyplot as plt

# =========================
# CARGA DE DATOS
# =========================

df = pd.read_csv("Sample_ Superstore.csv")

print("\n=== CUSTOMER INTELLIGENCE ANALYSIS ===")

# =========================
# KPI GENERAL
# =========================

total_customers = df["Customer ID"].nunique()

print(f"Total Customers: {total_customers}")

# =========================
# TOP CLIENTES POR VENTAS
# =========================

top_sales = (
    df.groupby("Customer ID")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print("\nTop 10 Customers by Sales:")
print(top_sales)

# =========================
# TOP CLIENTES POR GANANCIA
# =========================

top_profit = (
    df.groupby("Customer ID")["Profit"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print("\nTop 10 Customers by Profit:")
print(top_profit)

# =========================
# CUSTOMER SUMMARY
# =========================

customer_summary = df.groupby("Customer ID").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Quantity": "sum",
    "Order ID": "count"
})

customer_summary.columns = [
    "Total Sales",
    "Total Profit",
    "Units Sold",
    "Total Orders"
]

print("\nCustomer Summary:")
print(customer_summary.head())

# =========================
# CUSTOMER SEGMENTATION
# =========================

customer_summary["Segment"] = pd.qcut(
    customer_summary["Total Sales"],
    q=4,
    labels=["Regular", "Silver", "Gold", "VIP"]
)

print("\nCustomer Segments:")
print(customer_summary["Segment"].value_counts())

# =========================
# CUSTOMER SEGMENTS CHART
# =========================

segment_counts = customer_summary["Segment"].value_counts()

plt.figure(figsize=(8,6))
segment_counts.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Customer Segmentation")
plt.ylabel("")

plt.tight_layout()

plt.savefig("customer_segments.png")

plt.close()

print("\nCustomer segmentation chart saved.")

# =========================
# TOP 10 CUSTOMERS BY SALES
# =========================

top_sales_chart = (
    customer_summary["Total Sales"]
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,6))

top_sales_chart.plot(kind="bar")

plt.title("Top 10 Customers by Sales")
plt.xlabel("Customer ID")
plt.ylabel("Sales")

plt.tight_layout()

plt.savefig("customer_sales_top10.png")

plt.close()

print("Top Sales chart saved.")

# =========================
# TOP 10 CUSTOMERS BY PROFIT
# =========================

top_profit_chart = (
    customer_summary["Total Profit"]
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,6))

top_profit_chart.plot(kind="bar")

plt.title("Top 10 Customers by Profit")
plt.xlabel("Customer ID")
plt.ylabel("Profit")

plt.tight_layout()

plt.savefig("customer_profit_top10.png")

plt.close()

print("Top Profit chart saved.")

# =========================
# PARETO ANALYSIS
# =========================

pareto = customer_summary["Total Sales"].sort_values(
    ascending=False
)

cumulative_sales = (
    pareto.cumsum() /
    pareto.sum()
) * 100

plt.figure(figsize=(10,6))

plt.plot(
    range(len(cumulative_sales)),
    cumulative_sales
)

plt.axhline(
    y=80,
    linestyle="--"
)

plt.title(
    "Pareto Analysis - Customer Sales"
)

plt.xlabel("Customers Ranked by Sales")

plt.ylabel("Cumulative Sales (%)")

plt.tight_layout()

plt.savefig("pareto_customers.png")

plt.close()

print("Pareto chart saved.")

# =========================
# EXECUTIVE KPIs
# =========================

top_sales_customer = customer_summary[
    "Total Sales"
].idxmax()

top_sales_value = customer_summary[
    "Total Sales"
].max()

top_profit_customer = customer_summary[
    "Total Profit"
].idxmax()

top_profit_value = customer_summary[
    "Total Profit"
].max()

worst_profit_customer = customer_summary[
    "Total Profit"
].idxmin()

worst_profit_value = customer_summary[
    "Total Profit"
].min()

print("\n=== EXECUTIVE KPIs ===")

print(
    f"Top Revenue Customer: "
    f"{top_sales_customer} "
    f"(${top_sales_value:,.2f})"
)

print(
    f"Top Profit Customer: "
    f"{top_profit_customer} "
    f"(${top_profit_value:,.2f})"
)

print(
    f"Least Profitable Customer: "
    f"{worst_profit_customer} "
    f"(${worst_profit_value:,.2f})"
)

# =========================
# VIP CONTRIBUTION
# =========================

vip_customers = customer_summary[
    customer_summary["Segment"] == "VIP"
]

vip_sales_pct = (
    vip_customers["Total Sales"].sum()
    / customer_summary["Total Sales"].sum()
) * 100

vip_profit_pct = (
    vip_customers["Total Profit"].sum()
    / customer_summary["Total Profit"].sum()
) * 100

print(
    f"\nVIP Customers generate "
    f"{vip_sales_pct:.2f}% of total sales"
)

print(
    f"VIP Customers generate "
    f"{vip_profit_pct:.2f}% of total profit"
)

# =========================
# PARETO INSIGHT
# =========================

customers_needed = (
    cumulative_sales <= 80
).sum()

percentage_customers = (
    customers_needed /
    len(customer_summary)
) * 100

print(
    f"\n{percentage_customers:.2f}% "
    f"of customers generate "
    f"80% of sales"
)
# =========================
# EXECUTIVE SUMMARY FILE
# =========================

summary = f"""
CUSTOMER INTELLIGENCE REPORT
============================

Total Customers: {total_customers}

Top Revenue Customer:
{top_sales_customer}
Revenue: ${top_sales_value:,.2f}

Top Profit Customer:
{top_profit_customer}
Profit: ${top_profit_value:,.2f}

Least Profitable Customer:
{worst_profit_customer}
Profit: ${worst_profit_value:,.2f}

VIP Customers Contribution:
Sales: {vip_sales_pct:.2f}%
Profit: {vip_profit_pct:.2f}%

Pareto Analysis:
{percentage_customers:.2f}% of customers generate 80% of sales

KEY FINDINGS
------------
1. Revenue is concentrated among VIP customers.
2. VIP customers generate most company profit.
3. Customer {worst_profit_customer} represents a profitability risk.
4. The dataset does not follow a strict 80/20 distribution.
5. Customer retention strategies should focus on VIP segments.
"""

with open(
    "executive_summary.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(summary)

print("\nExecutive summary exported.")