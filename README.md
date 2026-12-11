# Sistem Integrasi Data Kualitas Udara Berbasis OpenAQ REST API di Kecamatan Singosari, Kabupaten Malang

## 1. Deskripsi Proyek

Proyek ini merupakan implementasi sistem integrasi data kualitas udara menggunakan OpenAQ REST API v3. Sistem berfokus pada pengambilan, pengolahan, penyimpanan, dan penyajian data konsentrasi PM2.5 dari sensor yang berada di Kecamatan Singosari, Kabupaten Malang.

Data yang diperoleh dari OpenAQ API diproses menggunakan Python, kemudian disimpan ke dalam PostgreSQL. Sistem juga menerapkan proses ETL, pemeriksaan kualitas data (*data quality*), *batch processing*, *stream processing*, dan orkestrasi pipeline menggunakan Prefect.

Data yang telah disimpan dapat diakses melalui REST API yang dibangun menggunakan FastAPI dan ditampilkan dalam dashboard berbasis HTML, CSS, dan JavaScript.

## 2. Tujuan Proyek

Tujuan pengembangan sistem ini adalah:

1. Mengintegrasikan data kualitas udara dari OpenAQ REST API v3.
2. Mengambil dan menyimpan data pengukuran PM2.5 ke PostgreSQL.
3. Menerapkan proses ETL untuk pengolahan data.
4. Memeriksa kualitas dan konsistensi data.
5. Menerapkan batch processing dan stream processing.
6. Mengatur alur proses integrasi data menggunakan Prefect.
7. Menyediakan REST API untuk mengakses data hasil pengolahan.
8. Menampilkan informasi kualitas udara melalui dashboard.

## 3. Ruang Lingkup

Sistem memiliki ruang lingkup sebagai berikut:

| Komponen | Keterangan |
|---|---|
| Wilayah | Kecamatan Singosari, Kabupaten Malang |
| Sumber data | OpenAQ REST API v3 |
| Lokasi sensor | STT Satyabhakti |
| Location ID | 6144741 |
| Sensor ID | 14739443 |
| Parameter | PM2.5 |
| Satuan | µg/m³ |
| Database | PostgreSQL |
| Bahasa pemrograman | Python |

Proyek ini menggunakan data pengukuran dari satu sensor PM2.5 yang tersedia pada sumber OpenAQ. Oleh karena itu, hasilnya tidak dimaksudkan untuk mewakili seluruh wilayah Kabupaten Malang.

## 4. Arsitektur Sistem

Secara umum, alur integrasi data pada sistem adalah:

1. OpenAQ REST API menyediakan data pengukuran PM2.5.
2. Komponen ingestion mengambil data dari API.
3. Data diproses dan diperiksa melalui proses ETL dan data quality.
4. Data yang memenuhi pemeriksaan disimpan ke PostgreSQL.
5. Prefect mengatur urutan pelaksanaan pipeline.
6. FastAPI menyediakan endpoint untuk mengakses data dari database.
7. Dashboard mengambil data melalui REST API dan menampilkannya kepada pengguna.

### Diagram Arsitektur

```mermaid
flowchart TD
    A[OpenAQ REST API v3]
    B[Data Ingestion]
    C[ETL dan Data Quality]
    D[(PostgreSQL)]
    E[FastAPI REST API]
    F[Dashboard]
    G[Prefect Orchestration]
    H[Batch Processing]
    I[Stream Processing]

    A --> B
    B --> C
    C --> D
    G --> H
    G --> B
    H --> C
    A --> I
    I --> D
    D --> E
    E --> F
```

**Catatan:** Batch processing dan stream processing merupakan jalur pemrosesan yang berbeda. Pipeline Prefect mengatur proses ingestion dan pemeriksaan kualitas data, sedangkan stream processing menggunakan mekanisme Producer-Consumer tersendiri.

## 5. Teknologi yang Digunakan

| Teknologi | Fungsi |
|---|---|
| Python | Bahasa pemrograman utama |
| OpenAQ REST API v3 | Sumber data kualitas udara |
| PostgreSQL | Penyimpanan data |
| Docker | Menjalankan PostgreSQL dalam container |
| Requests | Mengakses OpenAQ API |
| Pandas | Mendukung pengolahan data |
| SQLAlchemy | Koneksi dan interaksi dengan database |
| Psycopg2 | Driver PostgreSQL |
| Python-dotenv | Membaca konfigurasi dari `.env` |
| Prefect | Orkestrasi pipeline |
| Schedule | Penjadwalan stream processing |
| FastAPI | Membangun REST API |
| Uvicorn | Menjalankan aplikasi FastAPI |
| HTML, CSS, JavaScript | Membangun dashboard |

## 6. Komponen Sistem

### 6.1 Data Ingestion

Data ingestion merupakan proses pengambilan data pengukuran dari OpenAQ REST API v3.

Proses ini menggunakan sensor ID `14739443` untuk mengambil data PM2.5. Data yang diperoleh kemudian disimpan ke PostgreSQL.

Pengambilan data dilakukan dengan mempertimbangkan rentang waktu pengukuran yang dibutuhkan.

File utama:

- `ingestion/test_api.py`
- `ingestion/check_sensor.py`
- `ingestion/fetch_measurements.py`

### 6.2 Database Storage

Sistem menggunakan PostgreSQL sebagai media penyimpanan data.

Database dijalankan menggunakan Docker agar konfigurasi database lebih mudah dikelola.

Tabel utama yang digunakan:

**Tabel `locations`**

Menyimpan informasi lokasi sensor, termasuk ID lokasi, nama lokasi, wilayah, dan koordinat.

**Tabel `sensors`**

Menyimpan informasi sensor, lokasi sensor, nama parameter, dan satuan pengukuran.

**Tabel `measurements`**

Menyimpan hasil pengukuran PM2.5, termasuk ID sensor, nilai pengukuran, satuan, dan waktu pengukuran.

Tabel measurements menggunakan kombinasi `sensor_id` dan `measured_at` sebagai batasan unik untuk mencegah penyimpanan data pengukuran yang sama secara berulang.

### 6.3 ETL dan Data Quality

ETL merupakan proses pengambilan, pengolahan, dan penyimpanan data.

Pada proyek ini, pemeriksaan kualitas data dilakukan untuk memastikan data yang disimpan memenuhi beberapa kriteria:

- Nilai pengukuran tidak kosong.
- Nilai pengukuran tidak negatif.
- Waktu pengukuran tidak kosong.
- Tidak terdapat duplikasi berdasarkan sensor dan waktu pengukuran.

File utama:

- `etl/data_quality.py`
- `etl/run_batch.py`

### 6.4 Batch Processing

Batch processing digunakan untuk menjalankan proses pengambilan dan pemeriksaan data secara berurutan.

Tahapannya:

1. Mengambil data dari OpenAQ API.
2. Menyimpan data ke PostgreSQL.
3. Menjalankan pemeriksaan kualitas data.
4. Menampilkan hasil proses.

File utama:

`etl/run_batch.py`

### 6.5 Stream Processing

Stream processing menggunakan pendekatan Producer-Consumer.

**Producer** bertugas mengambil data terbaru dari OpenAQ API dan memasukkannya ke antrean (*queue*).

**Consumer** mengambil data dari antrean, melakukan pemeriksaan sederhana, kemudian menyimpan data ke PostgreSQL.

Komponen stream processing:

- `streaming/producer.py`
- `streaming/consumer.py`
- `streaming/streaming.py`

Proses ini menggunakan antrean dalam memori Python (`queue.Queue`) dan penjadwalan menggunakan library Schedule.

### 6.6 Data Orchestration

Orkestrasi dilakukan menggunakan Prefect untuk mengatur pelaksanaan pipeline.

Pipeline terdiri dari dua task utama:

1. OpenAQ Data Ingestion.
2. Data Quality Check.

Prefect digunakan untuk memantau status pelaksanaan flow dan task melalui dashboard.

File utama:

`orchestration/pipeline.py`

Dashboard Prefect:

`http://127.0.0.1:4200`

### 6.7 REST API

REST API dibangun menggunakan FastAPI.

API digunakan sebagai penghubung antara database PostgreSQL dan dashboard.

Endpoint yang tersedia:

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/` | Menampilkan dashboard |
| GET | `/measurements?limit=10` | Mengambil data pengukuran terbaru |

Dokumentasi API tersedia melalui:

`http://127.0.0.1:8000/docs`

File utama:

`api/main.py`

### 6.8 Dashboard

Dashboard dibuat menggunakan HTML, CSS, dan JavaScript.

Informasi yang ditampilkan meliputi:

- Nilai PM2.5 terbaru yang tersimpan.
- Jumlah data pengukuran yang ditampilkan.
- ID sensor.
- Grafik pengukuran PM2.5.
- Tabel riwayat pengukuran.

Dashboard mengambil data melalui endpoint FastAPI dan melakukan pemuatan ulang data secara berkala setiap 60 detik.

File utama:

`frontend/index.html`

Pembaruan dashboard mengambil ulang data dari database melalui API. Proses ini tidak secara otomatis mengambil data baru dari OpenAQ; proses ingestion tetap dijalankan secara terpisah.

## 7. Struktur Direktori

```text
openaq-singosari/
│
├── api/
│   └── main.py
│
├── database/
│
├── data/
│
├── dashboard/
│
├── etl/
│   ├── data_quality.py
│   └── run_batch.py
│
├── frontend/
│   └── index.html
│
├── ingestion/
│   ├── check_sensor.py
│   ├── fetch_measurements.py
│   └── test_api.py
│
├── logs/
│
├── orchestration/
│   └── pipeline.py
│
├── streaming/
│   ├── producer.py
│   ├── consumer.py
│   └── streaming.py
│
├── docker-compose.yml
├── requirements.txt
├── test_connection.py
├── .gitignore
└── README.md
```

## 8. Instalasi dan Konfigurasi

### 8.1 Persyaratan

Pastikan perangkat telah memiliki:

- Python 3.12 atau versi yang kompatibel.
- Docker Desktop atau Docker Engine.
- WSL Ubuntu (jika menggunakan Windows).
- API key OpenAQ.

### 8.2 Clone Repository

```bash
git clone URL_REPOSITORY
cd openaq-singosari
```

Ganti `URL_REPOSITORY` dengan alamat repository GitHub milik pengguna.

### 8.3 Membuat Virtual Environment

```bash
python3 -m venv venv
```

Aktifkan virtual environment:

```bash
source venv/bin/activate
```

### 8.4 Menginstal Dependencies

```bash
pip install -r requirements.txt
```

### 8.5 Konfigurasi Environment

Buat file `.env` pada direktori utama proyek.

Contoh isi:

```env
DATABASE_URL=postgresql+psycopg2://openaq_user:PASSWORD_DATABASE@localhost:5432/openaq_db
OPENAQ_API_KEY=API_KEY_OPENAQ
```

Ganti `PASSWORD_DATABASE` dan `API_KEY_OPENAQ` dengan kredensial milik masing-masing pengguna.

**Penting:** Jangan mengunggah file `.env` ke GitHub. Gunakan `.gitignore` untuk mencegah file tersebut ikut terunggah.

### 8.6 Menjalankan PostgreSQL

Jalankan:

```bash
docker compose up -d
```

Periksa container:

```bash
docker ps
```

Pastikan container PostgreSQL berjalan.

## 9. Menjalankan Sistem

### 9.1 Menguji Koneksi Database

```bash
python test_connection.py
```

Jika berhasil, sistem menampilkan pesan bahwa koneksi database berhasil.

### 9.2 Menguji OpenAQ API

```bash
python ingestion/test_api.py
```

Untuk memeriksa informasi sensor:

```bash
python ingestion/check_sensor.py
```

### 9.3 Menjalankan Data Ingestion

```bash
python ingestion/fetch_measurements.py
```

### 9.4 Menjalankan Data Quality

```bash
python etl/data_quality.py
```

### 9.5 Menjalankan Batch Processing

```bash
python etl/run_batch.py
```

### 9.6 Menjalankan Prefect Server

Buka terminal pertama:

```bash
prefect server start
```

Biarkan terminal ini tetap berjalan.

### 9.7 Menjalankan Pipeline Prefect

Buka terminal kedua dan aktifkan virtual environment:

```bash
source venv/bin/activate
```

Kemudian jalankan:

```bash
python orchestration/pipeline.py
```

Dashboard Prefect dapat dibuka melalui:

`http://127.0.0.1:4200`

### 9.8 Menjalankan Stream Processing

Buka terminal terpisah:

```bash
python streaming/streaming.py
```

Untuk menghentikan proses, tekan `CTRL + C`.

### 9.9 Menjalankan REST API dan Dashboard

Buka terminal lain:

```bash
uvicorn api.main:app --reload
```

Dashboard dapat diakses melalui:

`http://127.0.0.1:8000`

Dokumentasi REST API:

`http://127.0.0.1:8000/docs`

## 10. Hasil Pengujian

Pengujian dilakukan terhadap komponen utama sistem.

| No. | Pengujian | Hasil |
|---|---|---|
| 1 | Koneksi PostgreSQL | Berhasil |
| 2 | Akses OpenAQ API | Berhasil, status HTTP 200 |
| 3 | Pengambilan data pengukuran | Berhasil |
| 4 | Penyimpanan data ke PostgreSQL | Berhasil |
| 5 | Pemeriksaan kualitas data | Lolos pemeriksaan |
| 6 | Batch processing | Berhasil |
| 7 | Producer-Consumer | Berhasil |
| 8 | Prefect pipeline | Completed |
| 9 | REST API | Berhasil, status HTTP 200 |
| 10 | Dashboard | Berhasil ditampilkan |
| 11 | Auto-refresh dashboard | Berhasil diuji |

### 10.1 Hasil Data Quality

Hasil pemeriksaan data pada pengujian terakhir:

| Pemeriksaan | Hasil |
|---|---:|
| Total data | 157 |
| Nilai kosong | 0 |
| Nilai negatif | 0 |
| Waktu kosong | 0 |
| Data duplikat | 0 |

Hasil tersebut menunjukkan bahwa seluruh 157 data yang diperiksa lolos kriteria pemeriksaan yang diterapkan.

### 10.2 Hasil Batch Processing

Pada salah satu pengujian batch:

- Data diterima dari API: 157.
- Data baru berhasil disimpan: 1.
- Total data setelah proses: 157.
- Pemeriksaan kualitas data: lolos.

Jumlah data baru dapat berbeda pada setiap eksekusi karena data yang sudah tersimpan tidak dimasukkan kembali.

### 10.3 Hasil Stream Processing

Pengujian stream processing menunjukkan:

- Data diterima Producer: 1.
- Data diproses Consumer: 1.
- Data baru disimpan: 0.

Tidak adanya data baru yang disimpan pada pengujian tersebut disebabkan data yang diproses sudah tersimpan sebelumnya.

### 10.4 Hasil REST API dan Dashboard

REST API berhasil memberikan respons HTTP 200 dan mengembalikan data pengukuran dari PostgreSQL.

Dashboard berhasil menampilkan nilai PM2.5, grafik, dan tabel riwayat pengukuran.

Dashboard juga berhasil diuji melakukan permintaan ulang ke endpoint `/measurements?limit=10` setiap 60 detik.

## 11. Keamanan dan Catatan Penggunaan

Beberapa hal yang perlu diperhatikan:

1. API key OpenAQ disimpan pada file `.env`.
2. Password database tidak disimpan langsung di dalam repository.
3. File `.env` dan direktori `venv/` tidak boleh diunggah ke GitHub.
4. Data dashboard berasal dari database lokal yang telah diisi melalui proses ingestion.
5. Stream processing yang digunakan masih menggunakan antrean dalam memori Python, bukan message broker terdistribusi.
6. Dashboard melakukan refresh data dari database, bukan pengambilan data langsung dari OpenAQ.
7. Ketersediaan dan frekuensi data pengukuran bergantung pada data yang disediakan oleh OpenAQ.

## 12. Pengembangan Selanjutnya

Pengembangan sistem selanjutnya dapat mencakup:

- Menambahkan lebih banyak lokasi dan sensor.
- Menambahkan parameter kualitas udara lainnya.
- Mengembangkan visualisasi grafik berdasarkan rentang waktu.
- Menambahkan sistem pencatatan log yang lebih lengkap.
- Mengembangkan mekanisme notifikasi ketika data baru tersedia.
- Menggunakan message broker untuk kebutuhan stream processing yang lebih besar.
- Melakukan deployment agar dashboard dapat diakses melalui internet.

## 13. Penutup

Proyek ini menunjukkan penerapan integrasi data menggunakan OpenAQ REST API, PostgreSQL, Python, ETL, batch processing, stream processing, Prefect, FastAPI, dan dashboard web.

Melalui sistem ini, data pengukuran PM2.5 dapat diambil, disimpan, diperiksa, dan ditampilkan dalam satu alur integrasi data.

---

**Dikembangkan sebagai proyek pembelajaran Data Engineering.**
