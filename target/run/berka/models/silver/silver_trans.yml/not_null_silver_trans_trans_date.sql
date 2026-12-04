
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select trans_date
from "berka"."silver"."silver_trans"
where trans_date is null



  
  
      
    ) dbt_internal_test