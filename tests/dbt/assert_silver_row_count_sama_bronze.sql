-- Gagal (mengembalikan 1 baris) kalau jumlah baris silver beda dengan bronze.
with b as (select count(*) as n from {{ source('bronze', 'trans') }}),
     s as (select count(*) as n from {{ ref('silver_trans') }})
select b.n as bronze, s.n as silver
from b, s
where b.n <> s.n
