
    

    create  table
      "berka"."gold"."dim_operation__dbt_tmp"
  
    
    as (
      with silver_trans as (

    select * from "berka"."silver"."silver_trans"

)

select distinct
    coalesce(operation, '(tanpa operasi)') as operation_key,
    case operation
        when 'VYBER' then 'Tarik Tunai'
        when 'VKLAD' then 'Setoran Tunai'
        when 'PREVOD NA UCET' then 'Transfer Keluar'
        when 'PREVOD Z UCTU' then 'Transfer Masuk'
        when 'VYBER KARTOU' then 'Tarik Tunai Kartu'
        else '(tanpa operasi)'
    end as operation_name
from silver_trans
    );
    
  