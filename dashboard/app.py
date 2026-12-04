import time

import duckdb
import streamlit as st

T0 = time.perf_counter()

DB = "data/berka.duckdb"


@st.cache_data
def query(sql):
    con = duckdb.connect(DB, read_only=True)
    df = con.execute(sql).df()
    con.close()
    return df


st.title("Dashboard Transaksi Bank Berka")

monthly = query("SELECT * FROM gold.monthly_summary ORDER BY year_month")

c1, c2, c3 = st.columns(3)
c1.metric("Total transaksi", f"{int(monthly['transaction_count'].sum()):,}")
c2.metric("Uang masuk", f"{monthly['cashflow_in'].sum():,.0f}")
c3.metric("Uang keluar", f"{monthly['cashflow_out'].sum():,.0f}")

st.subheader("Uang masuk vs keluar per bulan")
st.line_chart(monthly.set_index("year_month")[["cashflow_in", "cashflow_out"]])

st.subheader("Komposisi operasi")
ops = query("SELECT operation_name, transaction_count FROM gold.operation_summary")
st.bar_chart(ops.set_index("operation_name"))

st.subheader("Komposisi tujuan transaksi")
ks = query("SELECT ksymbol_name, transaction_count FROM gold.ksymbol_summary")
st.bar_chart(ks.set_index("ksymbol_name"))

st.subheader("5 transaksi terbaru")
latest = query("""
    SELECT trans_date AS tanggal, account_key AS rekening, direction AS arah,
           trans_type AS jenis, amount AS jumlah, balance AS saldo
    FROM gold.fact_transactions
    ORDER BY trans_date DESC, trans_id DESC
    LIMIT 5
""")
st.dataframe(latest, hide_index=True)

st.subheader("Hari lonjakan")
sp = query("""
    SELECT COUNT(*) FILTER (WHERE is_spike) AS total,
           COUNT(*) FILTER (WHERE is_spike AND is_month_end) AS akhir_bulan
    FROM gold.spike_days
""")
st.info(
    f"{int(sp['total'][0])} hari lonjakan, {int(sp['akhir_bulan'][0])} di antaranya "
    "akhir bulan (rutin: bunga dan biaya dibukukan saat itu)."
)

with st.expander("Lihat semua hari lonjakan"):
    spike_list = query("""
        SELECT summary_date                              AS tanggal,
               transaction_count                         AS transaksi,
               ROUND(avg_prev30, 1)                      AS rata2_30_hari_sebelumnya,
               ROUND(transaction_count / avg_prev30, 1)  AS kali_lipat
        FROM gold.spike_days
        WHERE is_spike
        ORDER BY summary_date DESC
    """)
    st.dataframe(spike_list, hide_index=True)

st.caption("Transaksi harian 1998 (puncak = akhir bulan)")
daily = query("""
    SELECT summary_date AS tanggal, transaction_count AS transaksi
    FROM gold.daily_summary
    WHERE summary_date >= '1998-01-01'
    ORDER BY summary_date
""")
st.line_chart(daily.set_index("tanggal"))

st.caption(f"Waktu eksekusi skrip: {time.perf_counter() - T0:.2f} detik")