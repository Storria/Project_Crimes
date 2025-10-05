select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    



select primary_description
from "crimes"."public"."stg_ucr_codes"
where primary_description is null



      
    ) dbt_internal_test