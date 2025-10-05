select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      



select
    1
from "crimes"."public"."stg_crimes"

where not(latitude latitude BETWEEN 41.6 AND 42.1)


      
    ) dbt_internal_test