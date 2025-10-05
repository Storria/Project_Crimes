
    
    

select
    iucr_code as unique_field,
    count(*) as n_records

from "crimes"."public"."stg_ucr_codes"
where iucr_code is not null
group by iucr_code
having count(*) > 1


