
import os
import requests
import queue
import random
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAQ_API_KEY")
SENSOR_ID = 14739443

DUMMY_SENSORS = [900001, 900002, 900003]

data_queue = queue.Queue()


def produce_openaq_data():
    print("\nProducer: Mengambil data dari OpenAQ...")

    now = datetime.now(timezone.utc)
    start = now - timedelta(hours=1)

    url = f"https://api.openaq.org/v3/sensors/{SENSOR_ID}/measurements"

    headers = {
        "X-API-Key": API_KEY
    }

    params = {
        "datetime_from": start.isoformat(),
        "datetime_to": now.isoformat(),
        "limit": 100
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        results = response.json().get("results", [])

        for item in results:
            item["source"] = "OpenAQ"
            data_queue.put(item)

        print("Producer: Data OpenAQ diterima:", len(results))

    except requests.RequestException as error:
        print("Producer: Gagal mengambil data:", error)


def produce_dummy_data():
    now = datetime.now(timezone.utc)

    for sensor_id in DUMMY_SENSORS:
        value = round(random.uniform(10, 80), 2)

        item = {
            "sensor_id": sensor_id,
            "value": value,
            "unit": "µg/m³",
            "measured_at": now.isoformat(),
            "source": "SIMULASI"
        }

        data_queue.put(item)

        print(
            f"Producer: Sensor dummy {sensor_id} "
            f"menghasilkan PM2.5 = {value}"
        )


def produce_data():
    produce_openaq_data()
    produce_dummy_data()

    print("Producer: Total antrean:", data_queue.qsize())
