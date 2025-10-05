{{ 
    config(
        materialized='table',
        tags=['fact','arrests','golden']
    ) 
}}

select
    arrest_id,
    case_number,
    arrest_date,
    arrestee_race,
    iucr_code as primary_charge_code,
    primary_description as primary_charge_description,
    charge_one_type as charge_type
from {{ ref('stg_arrests') }}