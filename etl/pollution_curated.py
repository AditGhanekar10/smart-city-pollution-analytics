import pandas as pd
import os
from datetime import datetime

# -----------------------------
# PATHS
# -----------------------------
CLEAN_DIR = "data/clean/pollution"
CURATED_DIR = "data/curated/pollution"

os.makedirs(CURATED_DIR, exist_ok=True)

# -----------------------------
# LOAD LATEST CLEAN FILE
# -----------------------------
files = sorted(
    [f for f in os.listdir(CLEAN_DIR) if f.endswith(".csv")],
    reverse=True
)

latest_file = os.path.join(CLEAN_DIR, files[0])
print(f"📂 Reading clean file: {latest_file}")

df = pd.read_csv(latest_file, parse_dates=["timestamp"])

# -----------------------------
# CURATION (DAILY AGGREGATION)
# -----------------------------
df["date"] = df["timestamp"].dt.date

df_daily = (
    df.groupby("date")
      .agg(avg_pm2_5=("pm2_5", "mean"))
      .reset_index()
)

print("\n📊 Curated data preview:")
print(df_daily.head())

# -----------------------------
# SAVE CURATED DATA
# -----------------------------
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_file = f"pollution_curated_daily_{timestamp}.csv"
output_path = os.path.join(CURATED_DIR, output_file)

df_daily.to_csv(output_path, index=False)

print(f"✅ Curated data saved at: {output_path}")
