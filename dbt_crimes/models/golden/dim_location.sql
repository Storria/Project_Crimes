{{ 
    config(
        materialized='table',
        tags=['dim','locations','golden']
    ) 
}}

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
    from {{ ref('stg_crimes') }}
)

select
    *,
    {{ dbt_utils.generate_surrogate_key(['block', 'latitude', 'longitude', 'location_description', 'beat_id', 'district_id', 'ward_id', 'community_area_id', ]) }} as location_key
from unique_locations