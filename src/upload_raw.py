"""Upload SEKALI: 8 file mentah Berka dari data/raw/ ke MinIO (bucket `raw`, folder `berka/`).

    python src/upload_raw.py            # lewati objek yang sudah ada
    python src/upload_raw.py --force    # timpa

Bukan bagian `make pipeline`. File diunggah apa adanya (tanpa transformasi).
Butuh MinIO jalan (`docker compose up -d`) dan .env: MINIO_ENDPOINT, MINIO_ROOT_USER, MINIO_ROOT_PASSWORD, MINIO_BUCKET.
"""
import argparse
import os
from pathlib import Path

import boto3
from botocore.exceptions import ClientError
from dotenv import load_dotenv

TABLES = ["account", "card", "client", "disp", "district", "loan", "order", "trans"]
PREFIX = "berka/"


def s3_client():
    return boto3.client(
        "s3",
        endpoint_url=os.environ["MINIO_ENDPOINT"],
        aws_access_key_id=os.environ["MINIO_ROOT_USER"],
        aws_secret_access_key=os.environ["MINIO_ROOT_PASSWORD"],
        region_name="us-east-1",
    )


def find_file(raw_dir: Path, name: str) -> Path:
    for ext in (".asc", ".csv"):
        p = raw_dir / f"{name}{ext}"
        if p.exists():
            return p
    raise FileNotFoundError(f"{name}.asc atau {name}.csv tidak ada di {raw_dir}")


def exists(s3, bucket: str, key: str) -> bool:
    try:
        s3.head_object(Bucket=bucket, Key=key)
        return True
    except ClientError:
        return False


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw-dir", default="data/raw")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    load_dotenv()
    bucket = os.environ["MINIO_BUCKET"]
    s3 = s3_client()
    try:
        s3.head_bucket(Bucket=bucket)
    except ClientError:
        s3.create_bucket(Bucket=bucket)

    for name in TABLES:
        path = find_file(Path(args.raw_dir), name)
        key = f"{PREFIX}{path.name}"
        if exists(s3, bucket, key) and not args.force:
            print(f"SKIP  {key}: sudah ada (pakai --force untuk menimpa)")
            continue
        s3.upload_file(str(path), bucket, key)
        print(f"OK    {key}: {path.stat().st_size} byte")


if __name__ == "__main__":
    main()
