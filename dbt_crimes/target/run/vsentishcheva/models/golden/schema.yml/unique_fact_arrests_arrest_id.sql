select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    

select
    arrest_id as unique_field,
    count(*) as n_records

from "crimes"."public"."fact_arrests"
where arrest_id is not null
group by arrest_id
having count(*) > 1



      
    ) dbt_internal_test