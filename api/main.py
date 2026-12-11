
from fastapi import FastAPI
from fastapi.responses import FileResponse
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

app = FastAPI(
    title="OpenAQ Singosari API",
    description="REST API untuk data kualitas udara PM2.5 Kecamatan Singosari",
    version="1.0.0"
)


@app.get("/")
def home():
    return FileResponse("frontend/index.html")


@app.get("/measurements")
def get_measurements(limit: int = 10):
    query = text("""
        SELECT
            measurement_id,
            sensor_id,
            value,
            unit,
            measured_at
        FROM measurements
        ORDER BY measured_at DESC
        LIMIT :limit
    """)

    with engine.connect() as connection:
        result = connection.execute(query, {"limit": limit})

        data = [
            {
                "measurement_id": row.measurement_id,
                "sensor_id": row.sensor_id,
                "value": float(row.value),
                "unit": row.unit,
                "measured_at": row.measured_at.isoformat()
            }
            for row in result
        ]

    return {
        "total": len(data),
        "data": data
    }
