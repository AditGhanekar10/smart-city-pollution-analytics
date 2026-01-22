import sqlite3
import pandas as pd
import os

# -----------------------------
# PATHS
# -----------------------------
DB_PATH = "database/pollution.db"
CURATED_DIR = "data/curated/pollution"

# -----------------------------
# LOAD LATEST CURATED CSV
# -----------------------------
files = sorted(
    [f for f in os.listdir(CURATED_DIR) if f.endswith(".csv")],
    reverse=True
)

latest_file = os.path.join(CURATED_DIR, files[0])
print(f"📂 Loading curated file: {latest_file}")

df = pd.read_csv(latest_file)

# -----------------------------
# CONNECT TO SQLITE
# -----------------------------
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# -----------------------------
# CREATE TABLE
# -----------------------------
cursor.execute("""
DROP TABLE IF EXISTS pollution_daily;
""")

cursor.execute("""
CREATE TABLE pollution_daily (
    date TEXT,
    avg_pm2_5 REAL
);
""")

# -----------------------------
# INSERT DATA
# -----------------------------
df.to_sql("pollution_daily", conn, if_exists="append", index=False)

conn.commit()
conn.close()

print("✅ Data loaded into SQLite table: pollution_daily")
