
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select district_id
from "berka"."gold"."dim_district"
where district_id is null



  
  
      
    ) dbt_internal_test