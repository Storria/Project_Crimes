select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    



select crime_datetime
from "crimes"."public"."stg_crimes"
where crime_datetime is null



      
    ) dbt_internal_test