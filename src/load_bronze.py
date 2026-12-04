"""Muat 8 file mentah ke `bronze.*` (semua kolom STRING, tanpa transformasi). Aman diulang, tetapi tidak perlu tiap run.

    python src/load_bronze.py                         # sumber MinIO, target sesuai WAREHOUSE di .env
    python src/load_bronze.py --target duckdb         # cadangan: data/berka.duckdb
    python src/load_bronze.py --source local          # baca dari data/raw (tanpa MinIO)

Cetak OK atau BEDA (jumlah baris file vs tabel) per tabel.
"""
import argparse
import csv
import os
import tempfile
from pathlib import Path

from dotenv import load_dotenv

TABLES = ["account", "card", "client", "disp", "district", "loan", "order", "trans"]


def local_file(raw_dir: Path, name: str) -> Path:
    for ext in (".asc", ".csv"):
        p = raw_dir / f"{name}{ext}"
        if p.exists():
            return p
    raise FileNotFoundError(f"{name}.asc atau {name}.csv tidak ada di {raw_dir}")


def fetch_from_minio(name: str, tmpdir: str) -> Path:
    from upload_raw import s3_client  # pakai klien yang sama

    s3 = s3_client()
    bucket = os.environ["MINIO_BUCKET"]
    for ext in (".asc", ".csv"):
        key = f"berka/{name}{ext}"
        dest = Path(tmpdir) / f"{name}{ext}"
        try:
            s3.download_file(bucket, key, str(dest))
            return dest
        except Exception:
            continue
    raise FileNotFoundError(f"berka/{name}.(asc|csv) tidak ada di bucket {bucket}")


def header_and_rows(path: Path):
    with open(path, newline="", encoding="utf-8") as f:
        r = csv.reader(f, delimiter=";", quotechar='"')
        header = next(r)
        n = sum(1 for _ in r)
    return header, n


def load_duckdb(path: Path, name: str, header):
    import duckdb

    db = os.getenv("DUCKDB_PATH", "data/berka.duckdb")
    Path(db).parent.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(db)
    con.execute("CREATE SCHEMA IF NOT EXISTS bronze")
    con.execute(
        f"CREATE OR REPLACE TABLE bronze.\"{name}\" AS SELECT * FROM read_csv(?, delim=';', quote='\"', header=true, all_varchar=true)",
        [str(path)],
    )
    n = con.execute(f'SELECT COUNT(*) FROM bronze."{name}"').fetchone()[0]
    con.close()
    return n


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", choices=["minio", "local"], default="minio")
    ap.add_argument("--raw-dir", default="data/raw")
    args = ap.parse_args()
    load_dotenv()
    target = "duckdb"
    load = load_duckdb

    with tempfile.TemporaryDirectory() as tmp:
        for name in TABLES:
            path = local_file(Path(args.raw_dir), name) if args.source == "local" else fetch_from_minio(name, tmp)
            header, expected = header_and_rows(path)
            actual = load(path, name, header)
            print(f"{'OK' if expected == actual else 'BEDA':5} {name}: file={expected} {target}={actual}")


if __name__ == "__main__":
    main()
