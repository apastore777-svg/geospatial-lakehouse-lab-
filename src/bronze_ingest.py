import pandas as pd
import os

BASE_DIR = os.getcwd()
FILE_PATH = os.path.join(BASE_DIR, "data", "raw", "simulated_arcgis_data.csv")

print(f"Reading file from: {FILE_PATH}")

df = pd.read_csv(FILE_PATH)

if df.empty:
    raise ValueError("Raw data file is empty")

df["ingestion_ts"] = pd.Timestamp.now()
df.to_csv("data/bronze_arcgis.csv", index=False)

print("Bronze layer created successfully")

