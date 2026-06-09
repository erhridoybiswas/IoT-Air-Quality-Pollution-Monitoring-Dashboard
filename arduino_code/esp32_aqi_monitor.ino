#include <DHT.h>
#include <WiFi.h>
#include <ThingSpeak.h>

// Wi-Fi credentials
const char* ssid = "YOUR_SSID";
const char* password = "YOUR_PASSWORD";

// ThingSpeak settings
unsigned long channelID = YOUR_CHANNEL_ID;
const char* apiKey = "YOUR_API_KEY";
WiFiClient client;

// Sensor pins
#define MQ135_PIN 34      // Analog pin for MQ135
#define DHTPIN 15
#define DHTTYPE DHT11
#define BUZZER_PIN 26
#define LED_PIN 27

DHT dht(DHTPIN, DHTTYPE);

// Thresholds
int AQI_GOOD = 50;
int AQI_MODERATE = 100;
int AQI_UNHEALTHY = 150;
int AQI_VERY_UNHEALTHY = 200;

void setup() {
  Serial.begin(115200);
  pinMode(MQ135_PIN, INPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(BUZZER_PIN, LOW);
  digitalWrite(LED_PIN, LOW);
  
  dht.begin();
  
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nWiFi connected");
  ThingSpeak.begin(client);
  
  Serial.println("Sensor warm-up (2 min) ...");
  delay(120000);  // MQ135 preheat
}

void loop() {
  // Read sensors
  int mqValue = analogRead(MQ135_PIN);  // 0-4095
  float temp = dht.readTemperature();
  float hum = dht.readHumidity();
  
  // Convert raw to AQI (mapping 0-4095 → 0-500)
  int aqi = map(mqValue, 0, 4095, 0, 500);
  aqi = constrain(aqi, 0, 500);
  
  // Classification
  String category;
  if (aqi <= AQI_GOOD) category = "Good";
  else if (aqi <= AQI_MODERATE) category = "Moderate";
  else if (aqi <= AQI_UNHEALTHY) category = "Unhealthy";
  else if (aqi <= AQI_VERY_UNHEALTHY) category = "Very Unhealthy";
  else category = "Hazardous";
  
  // Alert logic (buzzer & LED)
  if (aqi > AQI_UNHEALTHY) {
    digitalWrite(BUZZER_PIN, HIGH);
    digitalWrite(LED_PIN, HIGH);
  } else {
    digitalWrite(BUZZER_PIN, LOW);
    digitalWrite(LED_PIN, LOW);
  }
  
  // Serial monitor output
  Serial.print("AQI: "); Serial.print(aqi);
  Serial.print(" | Temp: "); Serial.print(temp);
  Serial.print("°C | Hum: "); Serial.print(hum);
  Serial.print("% | Category: "); Serial.println(category);
  
  // Send to ThingSpeak (fields: 1=AQI, 2=Temp, 3=Hum, 4=Category index)
  ThingSpeak.setField(1, aqi);
  ThingSpeak.setField(2, temp);
  ThingSpeak.setField(3, hum);
  ThingSpeak.setField(4, aqi > AQI_UNHEALTHY ? 1 : 0); // alert status
  int httpCode = ThingSpeak.writeFields(channelID, apiKey);
  if (httpCode == 200) Serial.println("Data sent to ThingSpeak");
  else Serial.println("ThingSpeak error");
  
  delay(15000);  // ThingSpeak free tier: 15 sec interval
}