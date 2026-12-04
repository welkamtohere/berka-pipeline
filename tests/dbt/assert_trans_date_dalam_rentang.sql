-- Gagal kalau ada transaksi di luar rentang data Berka (1993-01-01 sampai 1998-12-31).
select trans_id, trans_date
from {{ ref('fact_transactions') }}
where trans_date not between date '1993-01-01' and date '1998-12-31'
