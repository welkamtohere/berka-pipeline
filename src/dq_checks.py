import sys
import duckdb

DB = "data/berka.duckdb"

PK = {
    "dim_date": "date_key",
    "dim_operation": "operation_key",
    "dim_ksymbol": "ksymbol_key",
    "dim_district": "district_id",
    "dim_account": "account_key",
    "fact_transactions": "trans_id",
}

FK = [
    ("date_key", "dim_date"),
    ("account_key", "dim_account"),
    ("operation_key", "dim_operation"),
    ("ksymbol_key", "dim_ksymbol"),
]


def build_checks():
    checks = []
    for tabel, kolom in PK.items():
        checks.append((f"PK unik {tabel}",
                       f"SELECT COUNT(*) - COUNT(DISTINCT {kolom}) FROM gold.{tabel}"))
        checks.append((f"PK tidak null {tabel}",
                       f"SELECT COUNT(*) FROM gold.{tabel} WHERE {kolom} IS NULL"))
    for kolom, dim in FK:
        checks.append((f"FK {kolom} -> {dim}",
                       f"SELECT COUNT(*) FROM gold.fact_transactions f "
                       f"LEFT JOIN gold.{dim} d ON f.{kolom} = d.{kolom} "
                       f"WHERE d.{kolom} IS NULL"))
    checks += [
        ("direction hanya IN/OUT",
         "SELECT COUNT(*) FROM gold.fact_transactions WHERE direction NOT IN ('IN','OUT')"),
        ("trans_date dalam rentang",
         "SELECT COUNT(*) FROM gold.fact_transactions "
         "WHERE trans_date NOT BETWEEN DATE '1993-01-01' AND DATE '1998-12-31'"),
        ("bronze = silver",
         "SELECT ABS((SELECT COUNT(*) FROM bronze.trans) - (SELECT COUNT(*) FROM silver.silver_trans))"),
        ("silver = fakta",
         "SELECT ABS((SELECT COUNT(*) FROM silver.silver_trans) - (SELECT COUNT(*) FROM gold.fact_transactions))"),
    ]
    return checks


def run(con):
    gagal = 0
    for nama, sql in build_checks():
        bad = con.execute(sql).fetchone()[0]
        print(f"{'LULUS' if bad == 0 else 'GAGAL'}  {nama}: {bad} baris bermasalah")
        if bad != 0:
            gagal += 1
    return gagal


if __name__ == "__main__":
    con = duckdb.connect(DB, read_only=True)
    sys.exit(1 if run(con) else 0)