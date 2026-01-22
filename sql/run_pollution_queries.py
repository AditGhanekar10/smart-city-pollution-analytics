import sqlite3
import pandas as pd

print("\n🚀 Starting SQL analytics on pollution data...\n")

# -----------------------------
# DATABASE PATH
# -----------------------------
DB_PATH = "database/pollution.db"

# -----------------------------
# CONNECT TO SQLITE
# -----------------------------
conn = sqlite3.connect(DB_PATH)
print("✅ Connected to SQLite database")

# -----------------------------
# QUERIES
# -----------------------------
queries = [
    (
        "All Data",
        """
        SELECT * 
        FROM pollution_daily
        ORDER BY date;
        """
    ),
    (
        "Top 10 Most Polluted Days",
        """
        SELECT date, avg_pm2_5
        FROM pollution_daily
        ORDER BY avg_pm2_5 DESC
        LIMIT 10;
        """
    ),
    (
        "Least Polluted Days",
        """
        SELECT date, avg_pm2_5
        FROM pollution_daily
        ORDER BY avg_pm2_5 ASC
        LIMIT 10;
        """
    ),
    (
        "Overall Average PM2.5",
        """
        SELECT ROUND(AVG(avg_pm2_5), 2) AS overall_avg_pm25
        FROM pollution_daily;
        """
    ),
    (
        "Monthly Average PM2.5",
        """
        SELECT 
            SUBSTR(date, 1, 7) AS month,
            ROUND(AVG(avg_pm2_5), 2) AS avg_pm25
        FROM pollution_daily
        GROUP BY month
        ORDER BY month;
        """
    ),
    (
        "Days Exceeding WHO Safe Limit (PM2.5 > 15)",
        """
        SELECT date, avg_pm2_5
        FROM pollution_daily
        WHERE avg_pm2_5 > 15
        ORDER BY avg_pm2_5 DESC;
        """
    )
]

# -----------------------------
# RUN QUERIES
# -----------------------------
for title, query in queries:
    print("\n" + "=" * 60)
    print(f"📊 {title}")
    print("=" * 60)
    df = pd.read_sql_query(query, conn)
    print(df)

# -----------------------------
# CLOSE CONNECTION
# -----------------------------
conn.close()

print("\n✅ ALL SQL QUERIES EXECUTED SUCCESSFULLY")
print("🏁 Pipeline verification complete\n")
