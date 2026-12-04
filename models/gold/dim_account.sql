with source as (

    select * from {{ source('bronze', 'account') }}

)

select
    try_cast(account_id as bigint) as account_key,
    try_cast(district_id as integer) as district_id,
    frequency,
    strptime('19' || date, '%Y%m%d')::date as open_date
from source