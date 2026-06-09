# 🌫️ IoT Air Quality & Pollution Monitoring Dashboard

[![Platform](https://img.shields.io/badge/platform-ESP32%20%7C%20Python-blue)]()
[![License](https://img.shields.io/badge/license-MIT-green)]()

## Overview
This project monitors real-time air quality (AQI), temperature, and humidity using MQ135 and DHT11 sensors (or virtual simulation). Data is visualized on a live web dashboard with charts, alerts, and historical logging. Built for smart cities, schools, and industrial safety.

## Problem Statement
Poor air quality causes 7 million premature deaths annually. There is a need for low‑cost, real‑time monitoring systems that provide actionable insights through dashboards and alerts.

## Components (Hardware)
- ESP32 (Wi‑Fi enabled)
- MQ135 Air Quality Sensor
- DHT11 Temperature & Humidity Sensor
- Buzzer & LED
- Jumper wires & breadboard

## Architecture
![Architecture](images/architecture.png)
*See circuit_diagram/*

## Features
- ✅ Real‑time AQI calculation (0–500 scale)
- ✅ 5 pollution categories (Good → Hazardous)
- ✅ Visual & audible alerts (AQI > 150)
- ✅ Live dashboard with Chart.js line graph
- ✅ CSV data logging and report generation
- ✅ ThingSpeak cloud integration (optional)
- ✅ Fully functional simulation (no hardware needed)

## Setup & Execution

### Option 1: Virtual Simulation (No Hardware)
```bash
git clone https://github.com/yourusername/IoT-Air-Quality-Pollution-Monitoring-Dashboard.git
cd IoT-Air-Quality-Pollution-Monitoring-Dashboard
pip install -r requirements.txt
python main.py
Open http://localhost:5000

Option 2: Hardware (ESP32)
Install Arduino libraries: DHT sensor library, ThingSpeak, WiFi.

Update WiFi and ThingSpeak credentials in arduino_code/esp32_aqi_monitor.ino.

Connect components as per circuit diagram.

Upload code and open Serial Monitor.

Dashboard Preview
 /images folder

 Sample Output (CSV)
Timestamp	AQI	Temp	Humidity	Category	Alert
2026-06-09 14:30:22	45	24.5	58	Good	False
2026-06-09 14:30:27	178	26.1	62	Unhealthy	True
Future Improvements
Add PM2.5/PM10 sensor (PMS5003)

Integrate with Telegram/SMS alerts

Deploy dashboard to cloud (Render, Heroku)

Machine learning for pollution forecasting

Learning Outcomes
IoT sensor interfacing & calibration

Real‑time data pipelines & dashboarding

Microcontroller programming (ESP32/Arduino)

Full‑stack web development (Flask, Chart.js)

Project documentation & version control
