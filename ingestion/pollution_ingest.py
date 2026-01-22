import requests
import json
from datetime import datetime
import os

# -----------------------------
# API CONFIG
# -----------------------------
URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

params = {
    "latitude": 28.61,        # Delhi
    "longitude": 77.20,
    "hourly": "pm2_5"
}

# -----------------------------
# RAW DATA PATH
# -----------------------------
RAW_DIR = "data/raw/pollution"
os.makedirs(RAW_DIR, exist_ok=True)

# -----------------------------
# API CALL
# -----------------------------
response = requests.get(URL, params=params)

if response.status_code == 200:
    data = response.json()
    print("✅ Pollution data fetched successfully")

    # Timestamped filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_name = f"pollution_raw_{timestamp}.json"
    file_path = os.path.join(RAW_DIR, file_name)

    # Save raw JSON
    with open(file_path, "w") as f:
        json.dump(data, f, indent=2)

    print(f"📁 Raw data saved at: {file_path}")

else:
    print("❌ Failed to fetch pollution data")
    print("Status Code:", response.status_code)
    print(response.text)
