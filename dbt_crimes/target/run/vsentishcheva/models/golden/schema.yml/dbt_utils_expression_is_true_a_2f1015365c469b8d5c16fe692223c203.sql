select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      



select
    1
from "crimes"."public"."agg_daily_crimes"

where not(check_crime_counts total_crimes >= crimes_with_arrest)


      
    ) dbt_internal_test