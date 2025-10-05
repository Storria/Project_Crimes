select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      





with validation_errors as (

    select
        crime_date, primary_type, district_id, community_area_id
    from "crimes"."public"."agg_daily_crimes"
    group by crime_date, primary_type, district_id, community_area_id
    having count(*) > 1

)

select *
from validation_errors



      
    ) dbt_internal_test