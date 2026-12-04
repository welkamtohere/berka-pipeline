
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    

select
    operation_key as unique_field,
    count(*) as n_records

from "berka"."gold"."operation_summary"
where operation_key is not null
group by operation_key
having count(*) > 1



  
  
      
    ) dbt_internal_test