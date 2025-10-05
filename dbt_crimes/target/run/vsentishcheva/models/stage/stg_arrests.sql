
  create view "crimes"."public"."stg_arrests__dbt_tmp"
    
    
  as (
    

with ranked as (
    select
        a.*,
        c.iucr_code,
        c.primary_description,
        c.secondary_description,
        c.index_code,
        row_number() over (
            partition by a.arrest_id
            order by (a.arrest_date - c.crime_date) asc
        ) as rn
    from "crimes"."public"."silver_arrests" a
    inner join "crimes"."public"."stg_crimes" c
        on a.case_number = c.case_number
    where c.crime_date < a.arrest_date
)
select *
from ranked
where rn = 1
  );