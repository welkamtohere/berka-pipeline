
    

    create  table
      "berka"."gold"."monthly_summary__dbt_tmp"
  
    
    as (
      with daily as (

    select * from "berka"."gold"."daily_summary"

),

dim_date as (

    select * from "berka"."gold"."dim_date"

)

select
    d.year,
    d.month,
    concat(substr(d.date_key, 1, 4), '-', substr(d.date_key, 5, 2)) as year_month,
    sum(s.transaction_count) as transaction_count,
    sum(s.total_inflow) as cashflow_in,
    sum(s.total_outflow) as cashflow_out,
    sum(s.negative_balance_count) as negative_balance_count
from daily s
join dim_date d on s.date_key = d.date_key
group by d.year, d.month, year_month
order by d.year, d.month
    );
    
  