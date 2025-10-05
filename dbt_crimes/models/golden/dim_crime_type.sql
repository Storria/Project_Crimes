{{ 
    config(
        materialized='table',
        tags=['dim','codes','golden']
    ) 
}}

select
    iucr_code,
    primary_description,
    secondary_description,
    index_code
    -- surrogate key {{ dbt_utils.generate_surrogate_key(['iucr_code']) }} as crime_type_key
from {{ ref('stg_ucr_codes') }}
-- group by iucr_code, primary_description, secondary_description, index_code