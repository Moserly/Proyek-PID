from prefect import flow, task
import subprocess
import sys


@task(name="OpenAQ Data Ingestion")
def ingestion():
    subprocess.run(
        [sys.executable, "ingestion/fetch_measurements.py"],
        check=True
    )


@task(name="Data Quality Check")
def data_quality():
    subprocess.run(
        [sys.executable, "etl/data_quality.py"],
        check=True
    )


@flow(name="OpenAQ Data Integration Pipeline")
def openaq_pipeline():
    print("Memulai OpenAQ Pipeline...")

    ingestion()
    data_quality()

    print("OpenAQ Pipeline selesai!")


if __name__ == "__main__":
    openaq_pipeline()
