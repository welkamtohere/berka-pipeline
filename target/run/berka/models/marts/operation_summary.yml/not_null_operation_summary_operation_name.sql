
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select operation_name
from "berka"."gold"."operation_summary"
where operation_name is null



  
  
      
    ) dbt_internal_test