
  
    

  create  table "crimes"."public"."fact_crimes__dbt_tmp"
  
  
    as
  
  (
    

with enriched as (
    select
        c.*,
        case when c.primary_description in ('assault','battery','criminal sexual assault','homicide','human trafficking','kidnapping','robbery','sex offense') then 1 else 0 end as is_violent_crime,
        l.location_key
    from "crimes"."public"."stg_crimes" c
    left join "crimes"."public"."dim_location" l
        on c.block = l.block
        and c.latitude = l.latitude
        and c.longitude = l.longitude
        and c.location_description = l.location_description
        and c.beat_id IS NOT DISTINCT FROM l.beat_id
        and c.ward_id IS NOT DISTINCT FROM l.ward_id
        and c.community_area_id IS NOT DISTINCT FROM l.community_area_id
        and c.district_id IS NOT DISTINCT FROM l.district_id
)

select
    crime_id,
    case_number,
    crime_datetime,
    crime_date,
    crime_hour,
    crime_day_of_week,
    crime_month,
    crime_year,
    is_arrest,
    is_domestic,
    fbi_code,
    location_key,
    iucr_code,
    primary_description,
    secondary_description,
    index_code,
    is_violent_crime
from enriched
  );
  