import time

from producer import produce_data
from consumer import consume_data


def run_stream():
    print("\n================================")
    print("     OPENAQ STREAM PROCESSING")
    print("================================")

    produce_data()
    consume_data()


print("\nStream Processing sedang berjalan...")
print("Interval simulasi: 5 detik")
print("Tekan CTRL + C untuk menghentikan.")

while True:
    try:
        run_stream()
        time.sleep(5)

    except KeyboardInterrupt:
        print("\nStream Processing dihentikan.")
        break
