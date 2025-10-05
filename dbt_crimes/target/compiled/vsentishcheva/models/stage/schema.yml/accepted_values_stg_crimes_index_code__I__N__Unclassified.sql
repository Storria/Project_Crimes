
    
    

with all_values as (

    select
        index_code as value_field,
        count(*) as n_records

    from "crimes"."public"."stg_crimes"
    group by index_code

)

select *
from all_values
where value_field not in (
    'I','N','Unclassified'
)


