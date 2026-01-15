import snowflake.connector
import pandas as pd

conn = snowflake.connector.connect(
    user="USER",
    password="PASSWORD",
    account="ACCOUNT",
    warehouse="COMPUTE_WH",
    database="LAB_DB",
    schema="PUBLIC"
)

df = pd.read_csv("data/gold_sales_by_region.csv")

cursor = conn.cursor()

cursor.execute("""
CREATE OR REPLACE TABLE gold_sales_by_region (
    region_name STRING,
    total_sales FLOAT,
    stores INT
)
""")

for _, row in df.iterrows():
    cursor.execute(
        "INSERT INTO gold_sales_by_region VALUES (%s, %s, %s)",
        tuple(row)
    )

cursor.close()
conn.close()

print("Data loaded into Snowflake")

