
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select inhabitants
from "berka"."gold"."dim_district"
where inhabitants is null



  
  
      
    ) dbt_internal_test