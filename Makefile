# upload-raw dan load-bronze dijalankan SEKALI (aman diulang), TIDAK masuk pipeline.
.PHONY: up upload-raw load-bronze pipeline test
up:
	docker compose up -d
upload-raw:
	python src/upload_raw.py
load-bronze:
	python src/load_bronze.py
pipeline:
	dbt run --profiles-dir . --select path:models/silver path:models/gold
	dbt test --profiles-dir . --select path:models/silver path:models/gold
	python src/dq_checks.py
	dbt run --profiles-dir . --select path:models/marts
	dbt test --profiles-dir . --select path:models/marts
	python src/spike.py
test:
	pytest -q
