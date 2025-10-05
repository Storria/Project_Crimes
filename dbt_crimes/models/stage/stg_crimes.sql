{{ config(
    materialized='view',
    tags=['stage','crimes']
) }}


with base as (
    select *,
        extract(hour from crime_datetime) as crime_hour,
        extract(dow from crime_datetime) as crime_day_of_week,
        extract(month from crime_datetime) as crime_month,
        extract(year from crime_datetime) as crime_year
    from {{ source('chicago_crimes_silver', 'silver_crimes') }}
)
select
    c.*,
    u.primary_description,
    u.secondary_description,
    u.index_code
from base c
left join {{ ref('stg_ucr_codes') }} u
on c.iucr_code = u.iucr_code