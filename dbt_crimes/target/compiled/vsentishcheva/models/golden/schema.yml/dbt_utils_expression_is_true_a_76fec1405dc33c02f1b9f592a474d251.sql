



select
    1
from "crimes"."public"."agg_daily_crimes"

where not(total_crimes >= crimes_with_arrest)

