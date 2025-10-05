
  
    

  create  table "crimes"."public"."dim_crime_type__dbt_tmp"
  
  
    as
  
  (
    

select
    iucr_code,
    primary_description,
    secondary_description,
    index_code
    -- surrogate key md5(cast(coalesce(cast(iucr_code as TEXT), '_dbt_utils_surrogate_key_null_') as TEXT)) as crime_type_key
from "crimes"."public"."stg_ucr_codes"
-- group by iucr_code, primary_description, secondary_description, index_code
  );
  