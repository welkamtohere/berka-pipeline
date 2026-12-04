
    

    create  table
      "berka"."gold"."ksymbol_summary__dbt_tmp"
  
    
    as (
      with fact as (

    select * from "berka"."gold"."fact_transactions"

),

dim_ksymbol as (

    select * from "berka"."gold"."dim_ksymbol"

)

select
    k.ksymbol_key,
    k.ksymbol_name,
    count(*) as transaction_count,
    sum(f.amount) as total_amount
from fact f
join dim_ksymbol k on f.ksymbol_key = k.ksymbol_key
group by k.ksymbol_key, k.ksymbol_name
    );
    
  