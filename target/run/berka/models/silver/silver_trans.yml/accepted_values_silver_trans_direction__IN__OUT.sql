
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    

with all_values as (

    select
        direction as value_field,
        count(*) as n_records

    from "berka"."silver"."silver_trans"
    group by direction

)

select *
from all_values
where value_field not in (
    'IN','OUT'
)



  
  
      
    ) dbt_internal_test