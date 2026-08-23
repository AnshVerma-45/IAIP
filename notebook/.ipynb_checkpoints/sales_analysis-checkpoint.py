"""
Task 1: Sales Data Analysis
Data Analytics Internship - Intern Alpha

Objective: Analyze sales data to identify trends, seasonal effects,
and performance of different products.

INSTRUCTIONS BEFORE RUNNING:
1. Download a sales dataset from Kaggle (e.g. "Sample Superstore" or "Sales Data Sample")
2. Place the CSV file inside the data/ folder
3. Update the CSV_FILE, DATE_COL, SALES_COL, PRODUCT_COL variables below
   to match your dataset's actual column names
4. Run this file with: python sales_analysis.py
   (or copy cells into a Jupyter Notebook)
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ============ STEP 1: CONFIG (edit these to match your dataset) ============
CSV_FILE = "../data/your_file.csv"   # <-- change to your actual CSV filename
DATE_COL = "Order Date"               # <-- change to your date column name
SALES_COL = "Sales"                   # <-- change to your sales/revenue column name
PRODUCT_COL = "Product Name"          # <-- change to your product column name

# ============ STEP 2: LOAD DATA ============
df = pd.read_csv(CSV_FILE)
print("First 5 rows:")
print(df.head())
print("\nColumn info:")
print(df.info())
print("\nSummary statistics:")
print(df.describe())

# ============ STEP 3: CLEAN DATA ============
print("\nMissing values per column:")
print(df.isnull().sum())

df.dropna(subset=[DATE_COL, SALES_COL, PRODUCT_COL], inplace=True)
df.drop_duplicates(inplace=True)
df[DATE_COL] = pd.to_datetime(df[DATE_COL], errors="coerce")
df.dropna(subset=[DATE_COL], inplace=True)

# ============ STEP 4: TREND ANALYSIS (monthly sales) ============
monthly = df.groupby(df[DATE_COL].dt.to_period("M"))[SALES_COL].sum()

plt.figure(figsize=(12, 5))
plt.plot(monthly.index.astype(str), monthly.values, marker="o")
plt.xticks(rotation=45)
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("../images/monthly_trend.png")
plt.close()
print("\nSaved: images/monthly_trend.png")

# ============ STEP 5: PRODUCT PERFORMANCE ============
product_sales = df.groupby(PRODUCT_COL)[SALES_COL].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=product_sales.values, y=product_sales.index)
plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")
plt.tight_layout()
plt.savefig("../images/top_products.png")
plt.close()
print("Saved: images/top_products.png")

# ============ STEP 6: SEASONAL ANALYSIS (by quarter) ============
df["Quarter"] = df[DATE_COL].dt.quarter
quarterly = df.groupby("Quarter")[SALES_COL].mean()

plt.figure(figsize=(8, 5))
sns.barplot(x=quarterly.index, y=quarterly.values)
plt.title("Average Sales by Quarter")
plt.xlabel("Quarter")
plt.ylabel("Average Sales")
plt.tight_layout()
plt.savefig("../images/quarterly_sales.png")
plt.close()
print("Saved: images/quarterly_sales.png")

# ============ STEP 7: KEY INSIGHTS (auto-printed, edit wording for README) ============
best_month = monthly.idxmax()
best_product = product_sales.idxmax()
best_quarter = quarterly.idxmax()

print("\n=== KEY INSIGHTS ===")
print(f"Best performing month: {best_month} (Sales: {monthly.max():.2f})")
print(f"Top performing product: {best_product} (Sales: {product_sales.max():.2f})")
print(f"Best performing quarter: Q{best_quarter} (Avg Sales: {quarterly.max():.2f})")
