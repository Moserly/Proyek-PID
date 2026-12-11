import time
import schedule

from producer import produce_data
from consumer import consume_data


def run_stream():
    print("\n================================")
    print("     OPENAQ STREAM PROCESSING")
    print("================================")

    produce_data()
    consume_data()


# Jalankan sekali saat program dimulai
run_stream()

# Ulangi setiap 60 menit
schedule.every(60).minutes.do(run_stream)

print("\nStream Processing sedang berjalan...")
print("Tekan CTRL + C untuk menghentikan.")

while True:
    schedule.run_pending()
    time.sleep(1)
