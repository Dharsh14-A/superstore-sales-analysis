import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("D:/project 1/SuperStore Sales Analysis/data/Superstore_sales_cleaned.csv",parse_dates=["order_date", "ship_date"])

print("====== DATASET OVERVIEW ======")

print("Dataset shape:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nFirst five rows:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:",df.duplicated().sum())

print("\n====== Business KPIs ======")

total_sales = df["sales"].sum()
total_profit = df["profit"].sum()
total_orders = df["order_id"].nunique()
total_customers = df["customer_name"].nunique()
total_products = df["product_id"].nunique()
total_quantity = df["quantity"].sum()

overall_profit_margin = (total_profit / total_sales) * 100

print(f"Total Sales: {total_sales:,.2f}")
print(f"Total Profit: {total_profit:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Total Customers: {total_customers:,}")
print(f"Unique Products: {total_products:,}")
print(f"Total Quantity Sold: {total_quantity:,}")
print(f"Overall Profit Margin: {overall_profit_margin:,.2f}")

print("\n====== CATEGORY PERFORMANCE ======")
category_summary = df.groupby("category").agg(
    total_sales=("sales","sum"),total_profit=("profit","sum"))
category_summary["profit_margin_pct"] = (category_summary["total_profit"]/category_summary["total_sales"] * 100)
category_summary["profit_contribution_pct"] = (category_summary["total_profit"]/total_profit * 100)

print(category_summary.round(2).to_string())

print("\n ====== YEARLY SALES TREND ======")
yearly_sales = df.groupby("year")["sales"].sum().sort_index()

yearly_summary = yearly_sales.to_frame(name="total_sales")
yearly_summary["growth_pct"] = (yearly_summary["total_sales"].pct_change() * 100)

print(yearly_summary.round(2).to_string())

# DATA VISUALIZATION 

from pathlib import Path
output_dir = Path("visuals")
output_dir.mkdir(exist_ok=True)

# Chart 1: Yearly Sales Trend
plt.figure(figsize=(9,5))
plt.plot(
    yearly_sales.index,
    yearly_sales.values,
    marker="o"
)

plt.title("Yearly Sales Trend (2011-2014)")
plt.xlabel("Year")
plt.ylabel("Total Sales")
plt.xticks(yearly_sales.index)
plt.ticklabel_format(style="plain",axis="y")
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(output_dir / "yearly_sales_trend.png", dpi=300)
plt.show()
plt.close()

# Chart 2: Sales by Category 
sales_by_category = category_summary["total_sales"].sort_values()

plt.figure(figsize=(9,5))

sales_by_category.plot(kind="barh")

plt.title("Total Sales by Product Category")
plt.xlabel("Total Sales")
plt.ylabel("Category")
plt.ticklabel_format(style="plain",axis="x")
plt.tight_layout()

plt.savefig(output_dir / "sales_by_category.png", dpi=300)
plt.show()
plt.close()

# Chart 3: Profit by Category
profit_by_category = category_summary["total_profit"].sort_values()

plt.figure(figsize=(9,5))

profit_by_category.plot(kind="barh")

plt.title("Total Profit by Product Category")
plt.xlabel("Total profit")
plt.ylabel("Category")
plt.ticklabel_format(style="plain",axis="x")
plt.tight_layout()

plt.savefig(output_dir / "profit_by_category.png", dpi=300)
plt.show()
plt.close()

print("\nAll charts saved in the visuals folder.")

subcategory_summary = df.groupby("sub_category").agg(
    total_sales = ("sales","sum"),
    total_profit = ("profit","sum"),
    quantity_sold = ("quantity","sum"))

subcategory_summary["profit_margin_pct"] = (
    subcategory_summary["total_profit"] / subcategory_summary["total_sales"]
) * 100

subcategory_summary = subcategory_summary.sort_values(
    by="total_profit",ascending=False
)

print("\nSUB-CATEGORY PROFITABILITY ANALYSIS")
print(subcategory_summary.round(2).to_string())

print("\nTOP 5 SUB-CATEGORIES BY PROFIT")
print(subcategory_summary.head(5).round(2).to_string())

print("\nBOTTOM 5 SUB-CATEGOTIES BY PROFIT")
print(
    subcategory_summary.tail(5).sort_values(by="total_profit").round(2).to_string()
)

subcategory_summary.to_csv(output_dir / "subcategory_analysis.csv")
print("\nSub-category analysis saved sucessfully.")

discount_summary = df.groupby("discount").agg(
    total_sales=("sales","sum"),
    total_profit=("profit","sum"),
    total_orders=("order_id","nunique")
)

discount_summary["profit_margin_pct"] = (
    discount_summary["total_profit"]/discount_summary["total_sales"]
)*100

print("\nDISCOUNT ANALYSIS")
print(discount_summary.round(2).to_string())

discount_summary.to_csv(output_dir / "discount_analysis.csv")

print("\nDiscount analysis saved sucessfully.")

discount_margin = discount_summary["profit_margin_pct"].sort_index()

plt.figure(figsize=(10,6))
discount_margin.plot(kind="bar")

plt.title("Profit Margin by Discount Level")
plt.xlabel("Discount Level")
plt.ylabel("Profit Margin (%)")
plt.axhline(y=0, linestyle="--")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(output_dir / "profit_margin_by_discount.png",dpi = 300)

plt.show()
plt.close()

print("\nDiscount chart saved sucessfully.")

region_summary = df.groupby("region").agg(
    total_sales=("sales","sum"),
    total_profit=("profit","sum"),
    total_orders=("order_id","nunique")
)

region_summary["profit_margin_pct"]=(
    region_summary["total_profit"]/region_summary["total_sales"]
)*100

region_summary = region_summary.sort_values(by="total_sales",ascending=False)
print("\nREGIONAL SALES AND PROFIT ANALYSIS")
print(region_summary.round(2).to_string())

region_summary.to_csv(output_dir / "regional_analysis.csv")

#Chart 1: Sales by region
plt.figure(figsize=(10,6))

region_summary["total_sales"].sort_values().plot(kind="barh")

plt.title("Total Sales by Region")
plt.xlabel("Total Sales")
plt.ylabel("Region")
plt.ticklabel_format(style="plain", axis="x")
plt.tight_layout()

plt.savefig(output_dir / "sales_by_region.png",dpi=300)
plt.show()
plt.close()

#Chart 2: profit by region
plt.figure(figsize=(10,6))

region_summary["total_profit"].sort_values().plot(kind="barh")

plt.title("Total Profit by Region")
plt.xlabel("Total Profit")
plt.ylabel("Region")
plt.ticklabel_format(style="plain", axis="x")
plt.tight_layout()

plt.savefig(output_dir / "profit_by_region.png",dpi=300)
plt.show()
plt.close()

print("\nRegional analysis and charts saved successfully")

import pandas as pd

file_path = r"D:\project 1\SuperStore Sales Analysis\data\superstore_sales_cleaned.csv"

test_df = pd.read_csv(file_path)

print("CSV row count:", len(test_df))
print("CSV column count:", len(test_df.columns))

# CREATE MYSQL-COMPATIBLE CSV FILE

import pandas as pd

file_path = r"D:\project 1\SuperStore Sales Analysis\data\Superstore_sales_cleaned.csv"
df = pd.read_csv(file_path)

tsv_file = r"D:\project 1\SuperStore Sales Analysis\data\Superstore_mysql_import.tsv"

df.to_csv(tsv_file,sep="\t",index=False,encoding="utf-8")
print("TSV created sucessfully!")
print("Rows:", len(df))
print("Columns:", len(df.columns))


# CHECK TSV FILE SEPARATOR

file_path = r"D:\project 1\SuperStore Sales Analysis\data\superstore_mysql_import.tsv"

with open(file_path, "r", encoding="utf-8") as file:
    first_line = file.readline()

print("First line of TSV file:")
print(repr(first_line))

print("\nNumber of tab separators:", first_line.count("\t"))
print("Number of comma separators:", first_line.count(","))
