select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    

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



      
    ) dbt_internal_test