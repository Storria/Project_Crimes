
  create view "crimes"."public"."stg_ucr_codes__dbt_tmp"
    
    
  as (
    

with raw as (
    select *
    from "crimes"."public"."silver_ucr_codes"
)

select
    iucr_code,
    trim(lower(primary_description)) as primary_description,
    trim(lower(secondary_description)) as secondary_description,
    index_code
from raw
  );