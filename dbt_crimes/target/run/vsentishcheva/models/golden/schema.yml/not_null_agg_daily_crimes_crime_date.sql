select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    



select crime_date
from "crimes"."public"."agg_daily_crimes"
where crime_date is null



      
    ) dbt_internal_test