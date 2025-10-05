





with validation_errors as (

    select
        crime_date, primary_type, district_id, community_area_id
    from "crimes"."public"."agg_daily_crimes"
    group by crime_date, primary_type, district_id, community_area_id
    having count(*) > 1

)

select *
from validation_errors


