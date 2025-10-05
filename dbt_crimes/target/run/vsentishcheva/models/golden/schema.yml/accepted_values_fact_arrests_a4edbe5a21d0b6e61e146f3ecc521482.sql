select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    

with all_values as (

    select
        arrestee_race as value_field,
        count(*) as n_records

    from "crimes"."public"."fact_arrests"
    group by arrestee_race

)

select *
from all_values
where value_field not in (
    'AMER INDIAN / ALASKAN NATIVE','ASIAN / PACIFIC ISLANDER','BLACK','BLACK HISPANIC','WHITE','WHITE HISPANIC','UNKNOWN / REFUSED'
)



      
    ) dbt_internal_test