select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    



select total_crimes
from "crimes"."public"."agg_daily_crimes"
where total_crimes is null



      
    ) dbt_internal_test