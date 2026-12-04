
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select ksymbol_name
from "berka"."gold"."ksymbol_summary"
where ksymbol_name is null



  
  
      
    ) dbt_internal_test