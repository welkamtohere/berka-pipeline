
    

    create  table
      "berka"."gold"."dim_date__dbt_tmp"
  
    
    as (
      select
    strftime(d, '%Y%m%d') as date_key,
    d as date,
    year(d) as year,
    month(d) as month,
    (d = last_day(d)) as is_month_end
from (
    select unnest(generate_series(date '1993-01-01', date '1998-12-31', interval 1 day)) as d
)
    );
    
  