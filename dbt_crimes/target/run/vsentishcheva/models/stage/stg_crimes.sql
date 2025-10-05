
  create view "crimes"."public"."stg_crimes__dbt_tmp"
    
    
  as (
    


with base as (
    select *,
        extract(hour from crime_datetime) as crime_hour,
        extract(dow from crime_datetime) as crime_day_of_week,
        extract(month from crime_datetime) as crime_month,
        extract(year from crime_datetime) as crime_year
    from "crimes"."public"."silver_crimes"
)
select
    c.*,
    u.primary_description,
    u.secondary_description,
    u.index_code
from base c
left join "crimes"."public"."stg_ucr_codes" u
on c.iucr_code = u.iucr_code
  );