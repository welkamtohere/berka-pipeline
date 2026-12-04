with source as (

    select * from {{ source('bronze', 'district') }}

)

select
    try_cast(A1 as integer) as district_id,
    A2 as name,
    A3 as region,
    try_cast(A4 as integer) as inhabitants
from source