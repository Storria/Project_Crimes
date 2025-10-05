



select
    1
from "crimes"."public"."stg_crimes"

where not(latitude BETWEEN 41.6 AND 42.1)

