
    
    

with child as (
    select iucr_code as from_field
    from "crimes"."public"."stg_arrests"
    where iucr_code is not null
),

parent as (
    select iucr_code as to_field
    from "crimes"."public"."stg_ucr_codes"
)

select
    from_field

from child
left join parent
    on child.from_field = parent.to_field

where parent.to_field is null


