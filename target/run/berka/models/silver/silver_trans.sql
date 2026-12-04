
    

    create  table
      "berka"."silver"."silver_trans__dbt_tmp"
  
    
    as (
      with source as (

    select * from "berka"."bronze"."trans"

)

select
    try_cast(trans_id as bigint) as trans_id,
    try_cast(account_id as bigint) as account_id,
    strptime('19' || date, '%Y%m%d')::date as trans_date,
    case when type = 'PRIJEM' then 'IN' else 'OUT' end as direction,
    type as trans_type,
    nullif(trim(operation), '') as operation,
    try_cast(amount as decimal(18,2)) as amount,
    try_cast(balance as decimal(18,2)) as balance,
    nullif(trim(k_symbol), '') as k_symbol,
    nullif(trim(bank), '') as partner_bank,
    nullif(trim(account), '') as partner_account
from source
    );
    
  