
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    

select
    ksymbol_key as unique_field,
    count(*) as n_records

from "berka"."gold"."ksymbol_summary"
where ksymbol_key is not null
group by ksymbol_key
having count(*) > 1



  
  
      
    ) dbt_internal_test