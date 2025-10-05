select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    



select crime_id
from "crimes"."public"."stg_crimes"
where crime_id is null



      
    ) dbt_internal_test