{{ config(
    materialized='table'
) }}

with dates as (

    select
        dateadd(
            day,
            seq4(),
            to_date('2025-01-01')
        ) as full_date

    from table(
        generator(rowcount => 3650)
    )

)

select

    -- Surrogate key used in fact tables
    to_number(
        to_char(full_date, 'YYYYMMDD')
    ) as date_key,

    full_date,

    year(full_date) as year,

    quarter(full_date) as quarter,

    month(full_date) as month,

    monthname(full_date) as month_name,

    day(full_date) as day_of_month,

    dayofweek(full_date) as day_of_week,

    dayname(full_date) as day_name,

    weekofyear(full_date) as week_of_year,

    case
        when dayofweek(full_date) in (0, 6)
            then true
        else false
    end as is_weekend,

    case
        when month(full_date) in (12, 1, 2)
            then 'Winter'
        when month(full_date) in (3, 4, 5)
            then 'Spring'
        when month(full_date) in (6, 7, 8)
            then 'Summer'
        else 'Fall'
    end as season

from dates