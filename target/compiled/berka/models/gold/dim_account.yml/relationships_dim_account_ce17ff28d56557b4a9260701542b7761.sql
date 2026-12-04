
    
    

with child as (
    select district_id as from_field
    from "berka"."gold"."dim_account"
    where district_id is not null
),

parent as (
    select district_id as to_field
    from "berka"."gold"."dim_district"
)

select
    from_field

from child
left join parent
    on child.from_field = parent.to_field

where parent.to_field is null


