



select
    1
from "crimes"."public"."agg_daily_crimes"

where not(check_crime_counts total_crimes >= crimes_with_arrest)

