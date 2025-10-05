{{ config(
    materialized='view',
    tags=['stage','codes']
) }}

with raw as (
    select *
    from {{ source('chicago_crimes_silver', 'silver_ucr_codes') }}
)

select
    iucr_code,
    trim(lower(primary_description)) as primary_description,
    trim(lower(secondary_description)) as secondary_description,
    index_code
from raw