select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    



select primary_type
from "crimes"."public"."stg_crimes"
where primary_type is null



      
    ) dbt_internal_test