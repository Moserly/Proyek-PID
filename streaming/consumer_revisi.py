
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
from producer import data_queue
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)


def consume_data():
    print("\nConsumer: Memproses data dari antrean...")

    processed = 0
    inserted = 0

    while not data_queue.empty():
        item = data_queue.get()

        # Membedakan format data OpenAQ dan dummy
        if item.get("source") == "SIMULASI":
            sensor_id = item["sensor_id"]
            value = item["value"]
            unit = item["unit"]
            measured_at = item["measured_at"]

        else:
            sensor_id = 14739443
            value = item.get("value")
            unit = item.get("parameter", {}).get("units")

            period = item.get("period", {})
            datetime_from = period.get("datetimeFrom", {})
            measured_at = datetime_from.get("utc")

        if value is None or not measured_at:
            print("Consumer: Data tidak valid, dilewati.")
            continue

        query = text("""
            INSERT INTO measurements (
                sensor_id, value, unit, measured_at
            )
            VALUES (
                :sensor_id, :value, :unit, :measured_at
            )
            ON CONFLICT (sensor_id, measured_at)
            DO NOTHING
        """)

        with engine.begin() as connection:
            result = connection.execute(query, {
                "sensor_id": sensor_id,
                "value": value,
                "unit": unit,
                "measured_at": measured_at
            })

        processed += 1
        inserted += result.rowcount

    print("Consumer: Data diproses:", processed)
    print("Consumer: Data baru disimpan:", inserted)
