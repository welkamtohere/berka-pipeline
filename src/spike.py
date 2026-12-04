import duckdb

DB = "data/berka.duckdb"

SQL = """
CREATE OR REPLACE TABLE gold.spike_days AS
SELECT *,
  (transaction_count >= 100 AND transaction_count >= 3 * avg_prev30) AS is_spike
FROM (
  SELECT
    summary_date,
    is_month_end,
    transaction_count,
    AVG(transaction_count) OVER (
      ORDER BY summary_date
      ROWS BETWEEN 30 PRECEDING AND 1 PRECEDING
    ) AS avg_prev30
  FROM gold.daily_summary
)
"""


def main():
    con = duckdb.connect(DB)
    con.execute(SQL)

    total = con.execute("SELECT COUNT(*) FROM gold.spike_days WHERE is_spike").fetchone()[0]
    akhir_bulan = con.execute(
        "SELECT COUNT(*) FROM gold.spike_days WHERE is_spike AND is_month_end"
    ).fetchone()[0]
    print("hari lonjakan:", total)
    print("di antaranya akhir bulan:", akhir_bulan)
    con.close()


if __name__ == "__main__":
    main()