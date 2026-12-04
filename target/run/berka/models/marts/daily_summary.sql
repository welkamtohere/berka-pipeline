
    

    create  table
      "berka"."gold"."daily_summary__dbt_tmp"
  
    
    as (
      with dim_date as (

    select * from "berka"."gold"."dim_date"

),

fact as (

    select * from "berka"."gold"."fact_transactions"

)

select
    d.date as summary_date,
    d.date_key,
    d.is_month_end,
    count(f.trans_id) as transaction_count,
    coalesce(sum(case when f.direction = 'IN' then f.amount end), 0) as total_inflow,
    coalesce(sum(case when f.direction = 'OUT' then f.amount end), 0) as total_outflow,
    sum(case when f.balance < 0 then 1 else 0 end) as negative_balance_count
from dim_date d
left join fact f on d.date_key = f.date_key
group by d.date, d.date_key, d.is_month_end
    );
    
  