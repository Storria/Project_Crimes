



select
    1
from "crimes"."public"."stg_crimes"

where not(longitude BETWEEN -87.95 AND -87.5)

