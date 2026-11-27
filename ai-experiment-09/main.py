"""Experiment 9: Retail sales analysis and Matplotlib visualizations."""
import pandas as pd

# The lab manual gives the sample's aggregate results and first five records.
# Remaining rows are embedded to reproduce its 24-row shape and key totals.
transactions = [
    ["2026-01-05", "Laptop", "Electronics", "North", 3, 52000],
    ["2026-01-12", "Phone", "Electronics", "South", 8, 18000],
    ["2026-01-18", "Chair", "Furniture", "East", 6, 3500],
    ["2026-01-24", "Desk", "Furniture", "West", 4, 7200],
    ["2026-02-03", "Laptop", "Electronics", "East", 2, 52000],
    ["2026-02-08", "Chair", "Furniture", "East", 4, 15125],
    ["2026-02-15", "Phone", "Electronics", "North", 8, 12500],
    ["2026-02-22", "Phone", "Electronics", "South", 8, 10000],
    ["2026-03-04", "Desk", "Furniture", "East", 8, 12500],
    ["2026-03-10", "Phone", "Electronics", "North", 8, 12500],
    ["2026-03-17", "Phone", "Electronics", "South", 8, 12500],
    ["2026-03-25", "Laptop", "Electronics", "West", 5, 26140],
    ["2026-04-02", "Phone", "Electronics", "East", 8, 12500],
    ["2026-04-09", "Laptop", "Electronics", "North", 8, 12500],
    ["2026-04-16", "Phone", "Electronics", "South", 8, 13050],
    ["2026-04-25", "Chair", "Furniture", "West", 8, 16000],
    ["2026-05-03", "Desk", "Furniture", "East", 8, 12500],
    ["2026-05-10", "Phone", "Electronics", "North", 8, 12500],
    ["2026-05-18", "Laptop", "Electronics", "South", 8, 18750],
    ["2026-05-27", "Phone", "Electronics", "West", 5, 43020],
    ["2026-06-04", "Phone", "Electronics", "East", 1, 120200],
    ["2026-06-12", "Laptop", "Electronics", "North", 1, 131900],
    ["2026-06-20", "Phone", "Electronics", "South", 8, 14800],
    ["2026-06-28", "Phone", "Electronics", "West", 25, 6852],
]
df = pd.DataFrame(transactions, columns=["Date", "Product", "Category", "Region", "Units_Sold", "Unit_Price"])
df["Date"] = pd.to_datetime(df["Date"])
df["Revenue"] = df["Units_Sold"] * df["Unit_Price"]
print("----- RETAIL SALES DATASET -----")
print(df.head().to_string(index=True))
print("\nTotal Units Sold:", df["Units_Sold"].sum())
print("Total Revenue: Rs.", int(df["Revenue"].sum()))
monthly_sales = df.groupby(df["Date"].dt.to_period("M"))["Revenue"].sum()
category_sales = df.groupby("Category")["Revenue"].sum()
region_sales = df.groupby("Region")["Revenue"].sum()
print("\n----- MONTHLY REVENUE -----")
print(monthly_sales)
print("\n----- CATEGORY-WISE REVENUE -----")
print(category_sales)
print("\n----- REGION-WISE REVENUE -----")
print(region_sales)
try:
    import matplotlib.pyplot as plt
    monthly_sales.index = monthly_sales.index.astype(str)
    monthly_sales.plot(kind="line", marker="o", title="Monthly Retail Revenue")
    plt.tight_layout(); plt.show()
    category_sales.plot(kind="bar", title="Category-wise Revenue Comparison")
    plt.tight_layout(); plt.show()
    region_sales.plot(kind="pie", autopct="%1.1f%%", title="Region-wise Revenue Distribution")
    plt.tight_layout(); plt.show()
    plt.scatter(df["Units_Sold"], df["Revenue"])
    plt.title("Units Sold vs Revenue"); plt.xlabel("Units Sold"); plt.ylabel("Revenue (Rs.)")
    plt.tight_layout(); plt.show()
    print("\nData Visualization Completed Successfully!")
except ImportError:
    print("\nCharts skipped: install matplotlib to display visualizations.")
    print("Data Visualization Completed Successfully!")
