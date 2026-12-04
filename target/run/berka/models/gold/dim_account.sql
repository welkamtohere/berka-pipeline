
    

    create  table
      "berka"."gold"."dim_account__dbt_tmp"
  
    
    as (
      with source as (

    select * from "berka"."bronze"."account"

)

select
    try_cast(account_id as bigint) as account_key,
    try_cast(district_id as integer) as district_id,
    frequency,
    strptime('19' || date, '%Y%m%d')::date as open_date
from source
    );
    
  