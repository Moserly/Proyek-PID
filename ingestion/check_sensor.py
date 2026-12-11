import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAQ_API_KEY")

url = "https://api.openaq.org/v3/sensors/14739443"

headers = {
    "X-API-Key": API_KEY
}

response = requests.get(url, headers=headers, timeout=30)

print("Status API:", response.status_code)

response.raise_for_status()

data = response.json()

for sensor in data.get("results", []):
    print("ID Sensor:", sensor.get("id"))
    print("Nama Sensor:", sensor.get("name"))
    print("Parameter:", sensor.get("parameter"))
    print("Waktu Pengukuran Pertama:", sensor.get("datetimeFirst"))
    print("Waktu Pengukuran Terakhir:", sensor.get("datetimeLast"))
    print("Data Terbaru:", sensor.get("latest"))
