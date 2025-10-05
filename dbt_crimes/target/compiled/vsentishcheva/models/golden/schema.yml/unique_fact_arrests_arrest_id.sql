
    
    

select
    arrest_id as unique_field,
    count(*) as n_records

from "crimes"."public"."fact_arrests"
where arrest_id is not null
group by arrest_id
having count(*) > 1


