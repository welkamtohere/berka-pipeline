
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select year_month
from "berka"."gold"."monthly_summary"
where year_month is null



  
  
      
    ) dbt_internal_test