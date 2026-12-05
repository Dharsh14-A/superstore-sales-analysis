import pandas as pd
import mysql.connector
from getpass import getpass

file_path = r"D:\project 1\SuperStore Sales Analysis\data\Superstore_sales_cleaned.csv"

df = pd.read_csv(file_path)
print("CSV loaded sucessfully!")
print("Total rows:", len(df))
print("Total columns:", len(df.columns))

password = getpass("Enter your MySQL root password: ")
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password = password,
    database="superstore_db"
)

cursor = connection.cursor()

print("\nConnected to MySQL sucessfully!")

cursor.execute("DROP TABLE IF EXISTS superstore_sales")

create_table_query = """
CREATE TABLE superstore_sales (
    order_id VARCHAR(30),
    order_date DATE,
    ship_date DATE,
    ship_mode VARCHAR(30),
    customer_name VARCHAR(100),
    segment VARCHAR(30),
    state VARCHAR(100),
    country VARCHAR(100),
    market VARCHAR(30),
    region VARCHAR(50),
    product_id VARCHAR(30),
    category VARCHAR(50),
    sub_category VARCHAR(50),
    product_name TEXT,
    sales DECIMAL(15,2),
    quantity INT,
    discount DECIMAL(8,4),
    profit DECIMAL(18,8),
    shipping_cost DECIMAL(15,2),
    order_priority VARCHAR(20),
    year SMALLINT
)
"""

cursor.execute(create_table_query)

print("Table created successfully!")

df["order_date"] = pd.to_datetime(df["order_date"]).dt.date
df["ship_date"] = pd.to_datetime(df["ship_date"]).dt.date

df = df.where(pd.notna(df), None)

insert_query = """
INSERT INTO superstore_sales (
    order_id, order_date, ship_date, ship_mode,
    customer_name, segment, state, country, market,
    region, product_id, category, sub_category,
    product_name, sales, quantity, discount,
    profit, shipping_cost, order_priority, year
)
VALUES (
    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
)
"""

batch_size = 1000

for start in range(0, len(df), batch_size):

    batch = df.iloc[start:start + batch_size]

    records = list(batch.itertuples(index=False, name=None))

    cursor.executemany(insert_query, records)
    connection.commit()

    print(f"Inserted {min(start + batch_size, len(df))} / {len(df)} rows")

cursor.execute("SELECT COUNT(*) FROM superstore_sales")

total_rows = cursor.fetchone()[0]

print("\nIMPORT COMPLETED!")
print("Total records in MySQL:", total_rows)

cursor.close()
connection.close()

print("MySQL connection closed.")