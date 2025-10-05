
  
    

  create  table "crimes"."public"."dim_location__dbt_tmp"
  
  
    as
  
  (
    

with unique_locations as (
    select distinct
        block,
        location_description,
        latitude,
        longitude,
        x_coordinate,
        y_coordinate,
        beat_id,
        district_id,
        ward_id,
        community_area_id,
        concat(block, ' ', location_description) as location_full_text
    from "crimes"."public"."stg_crimes"
)

select
    *,
    md5(cast(coalesce(cast(block as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(latitude as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(longitude as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(location_description as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(beat_id as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(district_id as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(ward_id as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(community_area_id as TEXT), '_dbt_utils_surrogate_key_null_') as TEXT)) as location_key
from unique_locations
  );
  