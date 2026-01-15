import pandas as pd

df = pd.read_csv("data/raw/simulated_arcgis_data.csv")

df["ingestion_ts"] = pd.Timestamp.now()

df.to_csv("data/bronze_arcgis.csv", index=False)

print("Bronze layer created")

