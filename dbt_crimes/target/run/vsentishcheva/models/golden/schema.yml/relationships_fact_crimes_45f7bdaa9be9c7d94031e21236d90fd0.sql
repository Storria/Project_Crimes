select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    

with child as (
    select iucr_code as from_field
    from "crimes"."public"."fact_crimes"
    where iucr_code is not null
),

parent as (
    select iucr_code as to_field
    from "crimes"."public"."dim_crime_type"
)

select
    from_field

from child
left join parent
    on child.from_field = parent.to_field

where parent.to_field is null



      
    ) dbt_internal_test