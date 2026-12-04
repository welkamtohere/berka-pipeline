-- TRY_CAST diam-diam menghasilkan NULL kalau gagal.
-- Gagal kalau ada nilai yang di bronze berisi, tapi hasil cast-nya NULL.
-- Tipe harus sama dengan models/silver/silver_trans.sql.
-- depends_on: {{ ref('silver_trans') }}
select trans_id, account_id, amount, balance
from {{ source('bronze', 'trans') }}
where (nullif(trim(trans_id), '')   is not null and try_cast(trans_id as bigint) is null)
   or (nullif(trim(account_id), '') is not null and try_cast(account_id as bigint) is null)
   or (nullif(trim(amount), '')     is not null and try_cast(amount as decimal(18,2)) is null)
   or (nullif(trim(balance), '')    is not null and try_cast(balance as decimal(18,2)) is null)
