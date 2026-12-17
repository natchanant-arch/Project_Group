with order_dates as (
    select distinct cast(order_purchase_timestamp as date) as order_date
    from {{ ref('stg_orders') }}
    where order_purchase_timestamp is not null
)

select
    cast(strftime(order_date, '%Y%m%d') as integer) as date_key,
    order_date,
    extract(year from order_date) as year,
    extract(quarter from order_date) as quarter,
    extract(month from order_date) as month,
    extract(day from order_date) as day,
    strftime(order_date, '%B') as month_name,
    strftime(order_date, '%A') as day_name,
    extract(isodow from order_date) as day_of_week,
    current_timestamp as insertion_timestamp
from order_dates
