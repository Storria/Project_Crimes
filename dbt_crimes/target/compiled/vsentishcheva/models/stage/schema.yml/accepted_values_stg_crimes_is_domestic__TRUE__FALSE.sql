
    
    

with all_values as (

    select
        is_domestic as value_field,
        count(*) as n_records

    from "crimes"."public"."stg_crimes"
    group by is_domestic

)

select *
from all_values
where value_field not in (
    'TRUE','FALSE'
)


