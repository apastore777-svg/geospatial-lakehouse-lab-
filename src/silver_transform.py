import pandas as pd

df = pd.read_csv("data/bronze_arcgis.csv")

df = df.drop_duplicates()
df["sales"] = df["sales"].astype(float)

df["lat_long"] = df["latitude"].astype(str) + "," + df["longitude"].astype(str)

df.to_csv("data/silver_arcgis.csv", index=False)

print("Silver layer created")

