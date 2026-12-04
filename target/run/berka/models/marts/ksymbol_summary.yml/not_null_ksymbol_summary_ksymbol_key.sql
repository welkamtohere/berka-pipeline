
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select ksymbol_key
from "berka"."gold"."ksymbol_summary"
where ksymbol_key is null



  
  
      
    ) dbt_internal_test