select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    



select longitude
from "crimes"."public"."dim_location"
where longitude is null



      
    ) dbt_internal_test