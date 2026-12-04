
    
    

select
    operation_key as unique_field,
    count(*) as n_records

from "berka"."gold"."operation_summary"
where operation_key is not null
group by operation_key
having count(*) > 1


