import time
import random
from datetime import datetime
from python_simulation.data_logger import log_to_csv

# Global variable to store current reading (for Flask)
latest_reading = {
    "aqi": 45,
    "temperature": 25.0,
    "humidity": 60.0,
    "category": "Good",
    "alert": False,
    "timestamp": ""
}

def generate_aqi():
    # Realistic simulation: baseline 40-60, occasional spikes
    spike = random.choices([0, 1], weights=[0.85, 0.15])[0]
    if spike:
        return random.randint(150, 450)
    else:
        return random.randint(30, 80)

def get_category(aqi):
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Moderate"
    elif aqi <= 150:
        return "Unhealthy for Sensitive"
    elif aqi <= 200:
        return "Unhealthy"
    elif aqi <= 300:
        return "Very Unhealthy"
    else:
        return "Hazardous"

def start_simulation():
    global latest_reading
    print("Simulation started. Generating virtual sensor data every 5 seconds...")

    while True:
        aqi = generate_aqi()
        temperature = round(random.uniform(18.0, 35.0), 1)
        humidity = round(random.uniform(30.0, 80.0), 1)
        category = get_category(aqi)
        alert = aqi > 150
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        latest_reading = {
            "aqi": aqi,
            "temperature": temperature,
            "humidity": humidity,
            "category": category,
            "alert": alert,
            "timestamp": timestamp
        }

        log_to_csv(
            timestamp,
            aqi,
            temperature,
            humidity,
            category,
            alert
        )

        alert_str = "⚠️ ALERT! Hazardous air!" if alert else "Normal"

        print(
            f"[{timestamp}] AQI:{aqi} | "
            f"Temp:{temperature}°C | "
            f"Hum:{humidity}% | "
            f"{category} | {alert_str}"
        )

        time.sleep(5)