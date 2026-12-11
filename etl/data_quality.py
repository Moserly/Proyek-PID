from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)

print("================================")
print("     DATA QUALITY CHECK")
print("================================")

with engine.connect() as connection:

    # 1. Menghitung seluruh data
    total = connection.execute(
        text("SELECT COUNT(*) FROM measurements")
    ).scalar()

    # 2. Memeriksa nilai kosong
    null_values = connection.execute(
        text("SELECT COUNT(*) FROM measurements WHERE value IS NULL")
    ).scalar()

    # 3. Memeriksa nilai negatif
    negative_values = connection.execute(
        text("SELECT COUNT(*) FROM measurements WHERE value < 0")
    ).scalar()

    # 4. Memeriksa waktu kosong
    null_dates = connection.execute(
        text("SELECT COUNT(*) FROM measurements WHERE measured_at IS NULL")
    ).scalar()

    # 5. Memeriksa duplikasi
    duplicates = connection.execute(text("""
        SELECT COUNT(*)
        FROM (
            SELECT sensor_id, measured_at
            FROM measurements
            GROUP BY sensor_id, measured_at
            HAVING COUNT(*) > 1
        ) AS duplicate_data
    """)).scalar()

print("Total data:", total)
print("Nilai kosong:", null_values)
print("Nilai negatif:", negative_values)
print("Waktu kosong:", null_dates)
print("Data duplikat:", duplicates)

if null_values == 0 and negative_values == 0 and null_dates == 0 and duplicates == 0:
    print("\nHASIL: DATA LOLOS PEMERIKSAAN")
else:
    print("\nHASIL: DITEMUKAN DATA YANG PERLU DIPERIKSA")
