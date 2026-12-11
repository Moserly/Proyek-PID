
#!/bin/bash

# =====================================
# OPENAQ SINGOSARI - DEMO LAUNCHER
# =====================================

PROJECT_DIR="$HOME/openaq-singosari"

cd "$PROJECT_DIR" || exit 1

echo "====================================="
echo " OPENAQ SINGOSARI DEMO"
echo "====================================="

# Aktifkan virtual environment
source venv/bin/activate

# Jalankan PostgreSQL
echo "[1/4] Menyalakan PostgreSQL..."
docker compose up -d

# Jalankan Prefect Server
echo "[2/4] Menjalankan Prefect Server..."
if ! pgrep -f "prefect server start" > /dev/null; then
    nohup prefect server start > logs/prefect.log 2>&1 &
    sleep 10
else
    echo "Prefect Server sudah berjalan."
fi

# Jalankan FastAPI
echo "[3/4] Menjalankan FastAPI..."
if ! pgrep -f "uvicorn api.main:app" > /dev/null; then
    nohup uvicorn api.main:app --host 0.0.0.0 --port 8000 > logs/api.log 2>&1 &
    sleep 3
else
    echo "FastAPI sudah berjalan."
fi

# Jalankan Prefect Pipeline
echo "[4/4] Menjalankan Prefect Pipeline..."
python orchestration/pipeline.py

echo ""
echo "====================================="
echo " DEMO SIAP"
echo "====================================="
echo "Dashboard : http://localhost:8000"
echo "API Docs  : http://localhost:8000/docs"
echo "Prefect   : http://localhost:4200"
echo ""
echo "Log API     : logs/api.log"
echo "Log Prefect : logs/prefect.log"
