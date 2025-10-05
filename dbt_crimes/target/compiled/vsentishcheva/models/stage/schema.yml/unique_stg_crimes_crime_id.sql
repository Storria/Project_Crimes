
    
    

select
    crime_id as unique_field,
    count(*) as n_records

from "crimes"."public"."stg_crimes"
where crime_id is not null
group by crime_id
having count(*) > 1


