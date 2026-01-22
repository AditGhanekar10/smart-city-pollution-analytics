import json
import pandas as pd
import os

# -----------------------------
# LOAD LATEST RAW FILE
# -----------------------------
RAW_DIR = "data/raw/pollution"

files = sorted(
    [f for f in os.listdir(RAW_DIR) if f.endswith(".json")],
    reverse=True
)

latest_file = os.path.join(RAW_DIR, files[0])
print(f"📂 Reading file: {latest_file}")

with open(latest_file, "r") as f:
    data = json.load(f)

# -----------------------------
# CONVERT JSON → DATAFRAME
# -----------------------------
times = data["hourly"]["time"]
pm25_values = data["hourly"]["pm2_5"]

df = pd.DataFrame({
    "timestamp": pd.to_datetime(times),
    "pm2_5": pm25_values
})

# -----------------------------
# BASIC EDA
# -----------------------------
print("\n🔍 Data Preview:")
print(df.head())

print("\n📐 Data Info:")
print(df.info())

print("\n📊 Basic Statistics:")
print(df.describe())

print("\n🚨 Missing Values:")
print(df.isna().sum())
