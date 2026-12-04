-- Gagal (mengembalikan 1 baris) kalau jumlah baris fakta beda dengan bronze.
-- Dibandingkan ke bronze (bukan silver) supaya tes ini hanya ikut saat gold dites.
with b as (select count(*) as n from {{ source('bronze', 'trans') }}),
     f as (select count(*) as n from {{ ref('fact_transactions') }})
select b.n as bronze, f.n as fakta
from b, f
where b.n <> f.n
