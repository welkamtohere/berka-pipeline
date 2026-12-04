with b as (select count(*) as n from {{ source('bronze', 'trans') }}),
     f as (select count(*) as n from {{ ref('fact_transactions') }})
select b.n as bronze, f.n as fakta
from b, f
where b.n <> f.n
