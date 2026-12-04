import argparse
import os
import pandas as pd

import duckdb
import requests
from dotenv import load_dotenv

DB = "data/berka.duckdb"


def ambil_bulan(con, start, end):
    df = con.execute(
        "SELECT * FROM gold.monthly_summary WHERE year_month BETWEEN ? AND ? ORDER BY year_month",
        [start, end],
    ).df()
    return df.to_dict("records")

BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]


def bulan_lonjakan(con):
    # {year_month: (tanggal, jumlah transaksi, rata-rata 30 hari sebelumnya)}
    # untuk bulan yang hari terakhirnya is_spike
    rows = con.execute("""
        SELECT strftime(summary_date, '%Y-%m'), summary_date, transaction_count, avg_prev30
        FROM gold.spike_days
        WHERE is_month_end AND is_spike
    """).fetchall()
    return {r[0]: r[1:] for r in rows}

def send_msg(row, ada_lonjakan):
    total = int(row["transaction_count"])
    masuk = row["cashflow_in"]
    keluar = row["cashflow_out"]
    neg = int(row["negative_balance_count"])
    bersih = masuk - keluar
    tanda = "surplus" if bersih >= 0 else "defisit"
    hari = pd.Period(row["year_month"]).days_in_month  # perlu: import pandas as pd

    baris = [
        f"📊 <b>Laporan Transaksi Bank Berka</b>",
        f"📅 Periode: <b>{row['year_month']}</b>",
        "<i>Ringkasan seluruh rekening pada bulan ini (mata uang Kč).</i>",
        "",
        "<b>Aktivitas</b>",
        f"🧾 Total transaksi: <b>{total:,}</b>",
        f"📆 Rata-rata per hari: {total / hari:,.0f} transaksi",
        "",
        "<b>Arus uang</b>",
        f"⬇️ Masuk: {masuk:,.0f}",
        f"⬆️ Keluar: {keluar:,.0f}",
        f"{'🟢' if bersih >= 0 else '🔴'} Selisih bersih: <b>{bersih:+,.0f}</b> ({tanda})",
        "",
        "<b>Perhatian</b>",
        f"⚠️ Saldo negatif: {neg:,} transaksi ({neg / total:.1%} dari total)",
    ]
    if ada_lonjakan:
        tgl, jml, rata = ada_lonjakan
        tanggal = f"{tgl.day} {BULAN[tgl.month - 1]} {tgl.year}"
        baris += [
            "",
            "📈 <b>Lonjakan akhir bulan (rutin)</b>",
            f"{tanggal}: <b>{jml:,}</b> transaksi, {jml / rata:.1f}x rata-rata "
            f"30 hari sebelumnya ({rata:,.0f}).",
            "<i>Bunga dan biaya dibukukan serentak di akhir bulan, jadi ini pola biasa, "
            "bukan anomali.</i>",
        ]
    else:
        baris += [
            "",
            "✅ <b>Tidak ada lonjakan</b>",
            "<i>Jumlah transaksi bulan ini wajar, tidak ada hari yang melonjak.</i>",
        ]
    return "\n".join(baris)

def kirim(token, chat_id, teks):
    r = requests.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        data={"chat_id": chat_id, "text": teks, "parse_mode": "HTML"},        timeout=10,
    )
    r.raise_for_status()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", required=True)
    ap.add_argument("--end", required=True)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    load_dotenv()
    con = duckdb.connect(DB, read_only=True)
    lonjakan = bulan_lonjakan(con)
    for row in ambil_bulan(con, args.start, args.end):
        teks = send_msg(row, lonjakan.get(row["year_month"]))
        if args.dry_run:
            print(teks, "\n---")
        else:
            kirim(os.environ["TELEGRAM_BOT_TOKEN"], os.environ["TELEGRAM_CHAT_ID"], teks)


if __name__ == "__main__":
    main()