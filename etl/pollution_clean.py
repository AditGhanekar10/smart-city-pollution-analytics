import json
import pandas as pd
import os
from datetime import datetime

# -----------------------------
# PATHS
# -----------------------------
RAW_DIR = "data/raw/pollution"
CLEAN_DIR = "data/clean/pollution"

os.makedirs(CLEAN_DIR, exist_ok=True)

# -----------------------------
# LOAD LATEST RAW FILE
# -----------------------------
files = sorted(
    [f for f in os.listdir(RAW_DIR) if f.endswith(".json")],
    reverse=True
)

latest_file = os.path.join(RAW_DIR, files[0])
print(f"📂 Reading raw file: {latest_file}")

with open(latest_file, "r") as f:
    data = json.load(f)

# -----------------------------
# CREATE DATAFRAME
# -----------------------------
df = pd.DataFrame({
    "timestamp": pd.to_datetime(data["hourly"]["time"]),
    "pm2_5": data["hourly"]["pm2_5"]
})

print("\n📊 Raw data shape:", df.shape)

# -----------------------------
# CLEANING STEPS
# -----------------------------
df_clean = df.dropna()
df_clean = df_clean.sort_values("timestamp")

print("🧹 Clean data shape:", df_clean.shape)

# -----------------------------
# SAVE CLEAN DATA
# -----------------------------
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_file = f"pollution_clean_{timestamp}.csv"
output_path = os.path.join(CLEAN_DIR, output_file)

df_clean.to_csv(output_path, index=False)

print(f"✅ Clean data saved at: {output_path}")
