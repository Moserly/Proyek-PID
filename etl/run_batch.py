import subprocess
import sys
from datetime import datetime

def run_step(description, command):
    print(f"\n[{datetime.now()}] {description}")

    result = subprocess.run(command)

    if result.returncode != 0:
        print(f"GAGAL: {description}")
        sys.exit(result.returncode)

    print(f"BERHASIL: {description}")


print("================================")
print("       OPENAQ BATCH PROCESSING")
print("================================")

run_step(
    "Mengambil dan menyimpan data OpenAQ",
    [sys.executable, "ingestion/fetch_measurements.py"]
)

run_step(
    "Memeriksa kualitas data",
    [sys.executable, "etl/data_quality.py"]
)

print("\nSELURUH PROSES BATCH SELESAI!")
