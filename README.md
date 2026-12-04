# Berka Pipeline

Pipeline data (ELT, batch) untuk dataset transaksi bank Berka: 8 file mentah (1.056.320 transaksi, 4.500 rekening, 1993-1998) diolah menjadi star schema di DuckDB, lalu ditampilkan di dashboard Streamlit dan dilaporkan tiap akhir bulan lewat Telegram. Orkestrasi memakai Airflow, transformasi memakai dbt.

## Alur

```
data/raw (8 file) --> MinIO (raw/berka/)            [sekali, di luar pipeline]
data/raw ----------> bronze --> silver --> gold --> marts
                     (STRING)   (bersih)   (star     (ringkasan + lonjakan)
                                           schema)
                                   \__ quality gate (dbt test, gagal = berhenti) __/
marts --> Dashboard (Streamlit)
      --> Telegram (1 pesan per akhir bulan)
```

| Lapisan | Isi | Dibuat oleh |
|---|---|---|
| bronze | data mentah apa adanya, semua kolom teks | `src/load_bronze.py` |
| silver | `silver_trans`: tanggal, angka, dan arah transaksi (IN/OUT) dibersihkan | dbt `models/silver` |
| gold | `fact_transactions` + 5 dimensi (`dim_date`, `dim_operation`, `dim_ksymbol`, `dim_district`, `dim_account`) | dbt `models/gold` |
| marts | `daily_summary`, `monthly_summary`, `operation_summary`, `ksymbol_summary`, `spike_days` | dbt `models/marts` |

Warehouse adalah DuckDB lokal (`data/berka.duckdb`). Semua tabel dibangun ulang penuh tiap run, jadi menjalankan ulang aman (idempotent).

## Setup

Butuh Python 3.11 dan Docker.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # lalu isi sesuai kebutuhan
```

Isi penting `.env`: `WAREHOUSE=duckdb`, kredensial MinIO (`MINIO_ROOT_USER`, `MINIO_ROOT_PASSWORD` minimal 8 karakter), `MINIO_ENDPOINT=http://localhost:19000`, `MINIO_BUCKET=raw`. Token Telegram (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`) hanya diperlukan untuk mengirim pesan nyata. Letakkan 8 file Berka di `data/raw/`.

## Menjalankan

Sekali di awal (MinIO di port 19000, konsol di `http://localhost:19001`):

```bash
docker compose up -d
make upload-raw        # file mentah ke MinIO
make load-bronze       # MinIO ke tabel bronze di DuckDB
```

Pipeline transformasi (silver, gold, marts; tiap lapisan dites dbt). Berhenti di langkah pertama yang gagal:

```bash
make pipeline
make test              # jalankan semua tes dbt tanpa membangun ulang tabel
```

Dashboard:

```bash
streamlit run dashboard/app.py
```

Laporan Telegram (`--dry-run` hanya mencetak pesan):

```bash
python src/notify_telegram.py --dry-run --start 1998-10 --end 1998-12
```

### Airflow (opsional, menjalankan pipeline yang sama terjadwal)

```bash
cd airflow
docker compose up -d      # UI: http://localhost:8081
```

Dua DAG: `berka_pipeline` (bulanan: cek file, bronze, silver, gold, marts; tiap lapisan dbt run + test) yang memicu `berka_report` (Telegram). Jangan menjalankan `make pipeline` dan DAG bersamaan: DuckDB hanya mengizinkan satu penulis.

## Struktur

```
src/       load_bronze.py, upload_raw.py, notify_telegram.py
models/    sources.yml, silver/, gold/, marts/   (satu .sql dan satu .yml per model)
airflow/   docker-compose.yaml, dags/            (dag_pipeline_berka.py, dag_report_berka.py)
dashboard/ app.py
tests/dbt/ tes singular dbt (+ schema.yml berisi deskripsinya)
```

## Kualitas data

Semua pengecekan kualitas ada di dbt. Pipeline berhenti bila ada tes yang gagal:

- tes per kolom di file `.yml`: PK unik dan tidak kosong, FK tidak kosong dan nyambung ke dimensi, nilai `direction` hanya IN/OUT
- tes singular di `tests/dbt/`: jumlah baris bronze = silver = fakta, rentang tanggal 1993-01-01 sampai 1998-12-31, dan tidak ada nilai yang hilang diam-diam karena `TRY_CAST` gagal
## Catatan

- `trans_id` tidak berurutan waktu, jadi urutan dalam satu hari tidak pasti (diurut tanggal lalu `trans_id`).
- Hari lonjakan (jumlah transaksi sehari >= 3x rata-rata 30 hari sebelumnya dan >= 100): 71 hari, semuanya akhir bulan (bunga dan biaya dibukukan saat itu), jadi diberi label "lonjakan akhir bulan (rutin)".
- Tabel produk (pinjaman, kartu, order, client) belum dikerjakan (V2).
