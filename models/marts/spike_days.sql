-- Hari lonjakan: jumlah transaksi sehari >= 3x rata-rata 30 hari sebelumnya DAN >= 100.
-- Hari kosong ikut dihitung 0 karena daily_summary berisi semua 2.191 hari.
with daily as (

    select * from {{ ref('daily_summary') }}

),

with_avg as (

    select
        summary_date,
        is_month_end,
        transaction_count,
        avg(transaction_count) over (
            order by summary_date
            rows between 30 preceding and 1 preceding
        ) as avg_prev30
    from daily

)

select
    *,
    (transaction_count >= 100 and transaction_count >= 3 * avg_prev30) as is_spike
from with_avg
