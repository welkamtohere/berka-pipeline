"""
DAG 2: Report (laporan bulanan ke Telegram, dipicu berka_pipeline)

  telegram   <- src/notify_telegram.py untuk bulan dari conf["month"]

Mengirim pesan nyata (token dan chat id dibaca dari .env).
"""
from datetime import datetime

from airflow import DAG
from common import default_args, sh

MONTH = "{{ dag_run.conf.get('month', '1998-12') }}"

with DAG(
    dag_id="berka_report",
    start_date=datetime(1998, 1, 1),
    schedule=None,
    catchup=False,
    default_args=default_args,
) as dag:
    telegram = sh(
        "telegram",
        f"python src/notify_telegram.py --start {MONTH} --end {MONTH}",
    )