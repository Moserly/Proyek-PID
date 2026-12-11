import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAQ_API_KEY")

URL = "https://api.openaq.org/v3/sensors/14739443/measurements"

headers = {
    "X-API-Key": API_KEY
}

params = {
    "limit": 5
}

response = requests.get(
    URL,
    headers=headers,
    params=params,
    timeout=30
)

print("Status API:", response.status_code)

response.raise_for_status()

data = response.json()

print("Jumlah data ditemukan:", len(data.get("results", [])))
print("Data pengukuran:")

for item in data.get("results", []):
    print(item)
