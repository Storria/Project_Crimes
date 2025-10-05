select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      



select
    1
from "crimes"."public"."stg_crimes"

where not(longitude longitude BETWEEN -87.95 AND -87.5)


      
    ) dbt_internal_test