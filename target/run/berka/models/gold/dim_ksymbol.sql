
    

    create  table
      "berka"."gold"."dim_ksymbol__dbt_tmp"
  
    
    as (
      with silver_trans as (

    select * from "berka"."silver"."silver_trans"

)

select distinct
    coalesce(k_symbol, '(tanpa simbol)') as ksymbol_key,
    case k_symbol
        when 'UROK' then 'Bunga'
        when 'SANKC. UROK' then 'Bunga sanksi'
        when 'SLUZBY' then 'Biaya layanan'
        when 'SIPO' then 'Tagihan rumah tangga'
        when 'DUCHOD' then 'Pensiun'
        when 'POJISTNE' then 'Asuransi'
        when 'UVER' then 'Cicilan Pinjaman'
        else '(tanpa simbol)'
    end as ksymbol_name
from silver_trans
    );
    
  