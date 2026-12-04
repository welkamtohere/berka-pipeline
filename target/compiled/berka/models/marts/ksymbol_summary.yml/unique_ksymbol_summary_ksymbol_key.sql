
    
    

select
    ksymbol_key as unique_field,
    count(*) as n_records

from "berka"."gold"."ksymbol_summary"
where ksymbol_key is not null
group by ksymbol_key
having count(*) > 1


