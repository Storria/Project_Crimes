
  
    

  create  table "crimes"."public"."agg_daily_crimes__dbt_tmp"
  
  
    as
  
  (
    

select
    c.crime_date,
    c.primary_description as primary_type,
    l.district_id,
    l.community_area_id,
    count(*) as total_crimes,
    sum(case when c.is_arrest = true then 1 else 0 end) as crimes_with_arrest,
    sum(case when c.is_domestic = true then 1 else 0 end) as domestic_crimes
from "crimes"."public"."fact_crimes" c
left join "crimes"."public"."dim_location" l on c.location_key = l.location_key
group by 1,2,3,4
  );
  