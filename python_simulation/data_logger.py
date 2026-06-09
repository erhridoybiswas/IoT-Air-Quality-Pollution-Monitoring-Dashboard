import csv
import os

CSV_FILE = "data/aqi_log.csv"
REPORT_FILE = "outputs/report.txt"

def ensure_directories():
    os.makedirs("data", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)

def log_to_csv(timestamp, aqi, temp, hum, category, alert):
    ensure_directories()
    file_exists = os.path.isfile(CSV_FILE)
    with open(CSV_FILE, mode='a', newline='') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Timestamp", "AQI", "Temperature(C)", "Humidity(%)", "Category", "Alert"])
        writer.writerow([timestamp, aqi, temp, hum, category, alert])

def generate_report():
    ensure_directories()
    if not os.path.exists(CSV_FILE):
        return "No data yet."
    import pandas as pd
    df = pd.read_csv(CSV_FILE)
    avg_aqi = df["AQI"].mean()
    max_aqi = df["AQI"].max()
    unhealthy_count = df[df["AQI"] > 150].shape[0]
    report = f"""
========== AIR QUALITY REPORT ==========
Period: {df['Timestamp'].iloc[0]} to {df['Timestamp'].iloc[-1]}
Average AQI: {avg_aqi:.1f}
Maximum AQI: {max_aqi}
Unhealthy events (AQI>150): {unhealthy_count}
Total records: {len(df)}
========================================
"""
    with open(REPORT_FILE, 'w') as f:
        f.write(report)
    return report