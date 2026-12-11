import os
import requests
import queue
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAQ_API_KEY")
SENSOR_ID = 14739443

data_queue = queue.Queue()

def produce_data():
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
            data_queue.put(item)

        print("Producer: Data diterima:", len(results))
        print("Producer: Jumlah antrean:", data_queue.qsize())

    except requests.RequestException as error:
        print("Producer: Gagal mengambil data:", error)
