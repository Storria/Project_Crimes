select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    



select iucr_code
from "crimes"."public"."dim_crime_type"
where iucr_code is null



      
    ) dbt_internal_test