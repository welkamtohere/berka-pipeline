"""
DAG 1: Pipeline (data mentah -> bronze -> silver -> gold -> marts)

  check_raw_files  <- 8 file mentah ada di data/raw
        |
  bronze           <- load_bronze.py --source local (CREATE OR REPLACE)
        |
  silver           <- dbt run + test (silver_trans; jumlah baris, cast tidak gagal)
        |
  gold             <- dbt run + test (dimensi + fakta; PK, FK, jumlah baris, rentang tanggal)
        |
Tes dbt yang gagal membuat task merah, jadi pipeline berhenti di situ (quality gate).
        |
  marts            <- dbt run + test (daily/monthly/operation/ksymbol summary, spike_days)
        |
  trigger_report   <- memulai berka_report

Upload ke MinIO dijalankan sekali di luar Airflow (make upload-raw).
"""
from datetime import datetime

from airflow import DAG
from airflow.operators.trigger_dagrun import TriggerDagRunOperator
from common import dbt_layer, default_args, sh

with DAG(
    dag_id="berka_pipeline",
    start_date=datetime(1998, 1, 1),
    schedule="@monthly",
    catchup=False,
    default_args=default_args,
) as dag:
    check_raw_files = sh("check_raw_files", 'test "$(ls data/raw | wc -l)" -eq 8')
    bronze = sh("bronze", "python src/load_bronze.py --source local")
    silver = dbt_layer("silver", "path:models/silver")
    gold = dbt_layer("gold", "path:models/gold")
    marts = dbt_layer("marts", "path:models/marts")
    trigger_report = TriggerDagRunOperator(
        task_id="trigger_report",
        trigger_dag_id="berka_report",
        # Data Berka berakhir di 1998-12, jadi laporan otomatis memakai bulan terakhir itu.
        # ({{ ds[:7] }} akan menghasilkan bulan tahun berjalan yang tidak ada di data.)
        conf={"month": "1998-12"},
    )

    check_raw_files >> bronze >> silver >> gold >> marts >> trigger_report
