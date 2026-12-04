
    

    create  table
      "berka"."gold"."fact_transactions__dbt_tmp"
  
    
    as (
      with silver_trans as (

    select * from "berka"."silver"."silver_trans"

)

select
    trans_id,
    trans_date,
    strftime(trans_date, '%Y%m%d') as date_key,
    account_id as account_key,
    coalesce(operation, '(tanpa operasi)') as operation_key,
    coalesce(k_symbol, '(tanpa simbol)') as ksymbol_key,
    trans_type,
    direction,
    amount,
    balance,
    partner_bank,
    partner_account
from silver_trans
    );
    
  