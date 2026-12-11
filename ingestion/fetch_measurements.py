import os
import requests
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

API_KEY = os.getenv("OPENAQ_API_KEY")
DATABASE_URL = os.getenv("DATABASE_URL")

SENSOR_ID = 14739443

if not API_KEY or not DATABASE_URL:
    raise ValueError("Konfigurasi API atau database belum tersedia.")

url = f"https://api.openaq.org/v3/sensors/{SENSOR_ID}/measurements"

now = datetime.now(timezone.utc)
start = now - timedelta(days=7)

params = {
    "datetime_from": start.isoformat(),
    "datetime_to": now.isoformat(),
    "limit": 1000
}

headers = {
    "X-API-Key": API_KEY
}

print("Mengambil data PM2.5 dari OpenAQ...")

response = requests.get(
    url,
    headers=headers,
    params=params,
    timeout=30
)

response.raise_for_status()

results = response.json().get("results", [])

print("Jumlah data diterima:", len(results))

engine = create_engine(DATABASE_URL)

inserted = 0

with engine.begin() as connection:
    for item in results:
        value = item.get("value")
        period = item.get("period")

        if value is None or not period:
            continue

        datetime_from = period.get("datetimeFrom")

        if not datetime_from:
            continue

        measured_at = datetime_from.get("utc")

        if not measured_at:
            continue

        query = text("""
            INSERT INTO measurements (
                sensor_id,
                value,
                unit,
                measured_at
            )
            VALUES (
                :sensor_id,
                :value,
                :unit,
                :measured_at
            )
            ON CONFLICT (sensor_id, measured_at)
            DO NOTHING
        """)

        result = connection.execute(query, {
            "sensor_id": SENSOR_ID,
            "value": value,
            "unit": item["parameter"]["units"],
            "measured_at": measured_at
        })

        inserted += result.rowcount

print("Data baru berhasil disimpan:", inserted)
print("Proses ingestion selesai.")
