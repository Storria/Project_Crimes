select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    



select arrest_date
from "crimes"."public"."fact_arrests"
where arrest_date is null



      
    ) dbt_internal_test