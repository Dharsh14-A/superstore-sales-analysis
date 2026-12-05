import pandas as pd
data = "D:/project 1/SuperStore Sales Analysis/data/superstore_sales.csv"
df = pd.read_csv(data)

print("Dataset shape:", df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst five rows:")
print(df.head())

print("\nDataset information:")
df.info()

print("\nDuplicate rows:",df.duplicated().sum())

print("\nNumerical summary:")
print(df.describe())

print("\n======STEP 2: DATA QUALITY======")

print("\nSample sales values:")
print(df["sales"].head(10).tolist())

sales_numeric = pd.to_numeric(df["sales"],errors="coerce")

print("\nSales vales that cannot be converted:",sales_numeric.isna().sum())

print("\nSample order dates:")
print(df["order_date"].head(10).tolist())

order_dates = pd.to_datetime(df["order_date"],errors="coerce")
ship_dates = pd.to_datetime(df["ship_date"],errors="coerce")

print("\nInvalid order dates:",order_dates.isna().sum())
print("Invalid ship dates:",ship_dates.isna().sum())

print("ships dates before order dates:",(ship_dates < order_dates).sum())

print("\nNumerical summary:")
print(df[["quantity", "discount", "profit", "shipping_cost"]].describe().to_string())

print("\nNegative sales:",(sales_numeric < 0).sum())
print("Zero sales:",(sales_numeric == 0).sum())
print("Negative quantities:",(df["quantity"]<0).sum())
print("Negative shipping costs:",(df["shipping_cost"] < 0).sum())

print("\nDiscount value counts:")
print(df["discount"].value_counts().sort_index().to_string())

print("\nUnique order IDs:", df["order_id"].nunique())
print("Unique product IDs:", df["product_id"].nunique())
print("Unique customers:", df["customer_name"].nunique())

year_from_date = order_dates.dt.year

print("\nRows where year differs from order date:",(df["year"] != year_from_date).sum())

print("\nYear counts:")
print(df["year"].value_counts().sort_index().to_string())

print("\n====== STEP 3: INVESTIGATE ISSUES ======")

sales_numeric = pd.to_numeric(df["sales"],errors="coerce")
bad_sales = df.loc[sales_numeric.isna(),"sales"]

print("\nNumber of unconvertible sales values:",len(bad_sales))

print("\nFirst 30 problematic sales values:")
print(bad_sales.head(30).to_list())

print("\nMost common problematic sales values:")
print(bad_sales.value_counts().head(20).to_string())

order_dates_fixed = pd.to_datetime(df["order_date"],format="%d-%m-%Y",errors="coerce")
ship_dates_fixed = pd.to_datetime(df["ship_date"],format="%d-%m-%Y",errors="coerce")

print("\nInvalid order dates after correction:",order_dates_fixed.isna().sum())
print("Invalid ship dates after correction:",ship_dates_fixed.isna().sum())

print("ship dates before order dates:",(ship_dates_fixed < order_dates_fixed).sum())

year_from_date = order_dates_fixed.dt.year
print("Year mismatches after correstion:",(df["year"] != year_from_date).sum())

print("\nActual order years:")
print(year_from_date.value_counts().sort_index().to_string())

df_clean = df.copy()

df_clean["sales"] = pd.to_numeric(df_clean["sales"].astype(str).str.replace(",","",regex=False),errors="coerce")

df_clean["order_date"] = pd.to_datetime(df_clean["order_date"],format="%d-%m-%Y",errors="coerce")
df_clean["ship_date"] = pd.to_datetime(df_clean["ship_date"],format="%d-%m-%Y",errors="coerce")

print("\n====== STEP 4: CLEANING VALIDATION ======")

print("Sales values still missing after conversion:",df_clean["sales"].isna().sum())
print("Invalid order dates:",df_clean["order_date"].isna().sum())
print("Invalid ship dates:",df_clean["ship_date"].isna().sum())

print("Rows before cleaning:", len(df))
print("Rows after cleaning:",len(df_clean))

print("\nUpdated data types:")
print(df_clean.dtypes)

output_path = "D:/project 1/SuperStore Sales Analysis/data/Superstore_sales_cleaned.csv"
df_clean.to_csv(output_path, index=False)

print("\nCleaned dataset saved to:", output_path)