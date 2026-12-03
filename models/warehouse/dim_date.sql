with date_spine as (
    select cast(range as date) as date
    from range(date '2003-01-01', date '2007-01-01', interval 1 day)
)

select
    cast(strftime(date, '%Y%m%d') as integer) as date_key,
    date,
    extract(year from date) as year,
    extract(quarter from date) as quarter,
    extract(month from date) as month,
    extract(day from date) as day,
    strftime(date, '%B') as month_name,
    strftime(date, '%A') as day_name,
    extract(isodow from date) as day_of_week,
    current_timestamp as insertion_timestamp
from date_spine
