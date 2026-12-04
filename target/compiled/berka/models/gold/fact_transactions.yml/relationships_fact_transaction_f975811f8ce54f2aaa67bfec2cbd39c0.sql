
    
    

with child as (
    select ksymbol_key as from_field
    from "berka"."gold"."fact_transactions"
    where ksymbol_key is not null
),

parent as (
    select ksymbol_key as to_field
    from "berka"."gold"."dim_ksymbol"
)

select
    from_field

from child
left join parent
    on child.from_field = parent.to_field

where parent.to_field is null


