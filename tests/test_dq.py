import sys

import duckdb

sys.path.insert(0, "src")
import dq_checks


def test_dq_gagal_jika_trans_id_dobel():
    con = duckdb.connect("data/berka.duckdb", read_only=True)
    mem = duckdb.connect(":memory:")
    for schema in ("bronze", "silver", "gold"):
        mem.execute(f"CREATE SCHEMA {schema}")
    for schema, tabel in [("bronze", "trans"), ("silver", "silver_trans")] + [
        ("gold", t) for t in dq_checks.PK
    ]:
        df = con.execute(f"SELECT * FROM {schema}.{tabel}").df()
        mem.execute(f"CREATE TABLE {schema}.{tabel} AS SELECT * FROM df")

    assert dq_checks.run(mem) == 0
    mem.execute("INSERT INTO gold.fact_transactions SELECT * FROM gold.fact_transactions LIMIT 1")
    assert dq_checks.run(mem) > 0