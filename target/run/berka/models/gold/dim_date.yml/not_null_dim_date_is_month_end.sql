
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select is_month_end
from "berka"."gold"."dim_date"
where is_month_end is null



  
  
      
    ) dbt_internal_test