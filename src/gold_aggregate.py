import pandas as pd

df = pd.read_csv("data/silver_arcgis.csv")

gold = (
    df.groupby("region_name")
      .agg(
          total_sales=("sales", "sum"),
          stores=("store_id", "count")
      )
      .reset_index()
)

gold.to_csv("data/gold_sales_by_region.csv", index=False)

print("Gold layer created")

