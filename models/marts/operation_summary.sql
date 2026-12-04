with fact as (

    select * from {{ ref('fact_transactions') }}

),

dim_operation as (

    select * from {{ ref('dim_operation') }}

)

select
    o.operation_key,
    o.operation_name,
    count(*) as transaction_count,
    sum(f.amount) as total_amount
from fact f
join dim_operation o on f.operation_key = o.operation_key
group by o.operation_key, o.operation_name