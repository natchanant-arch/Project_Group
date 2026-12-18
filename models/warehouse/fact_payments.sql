select
    row_number() over (
        order by p.order_id, p.payment_sequential
    ) as payment_key,
    cast(strftime(cast(o.order_purchase_timestamp as date), '%Y%m%d') as integer) as order_date_key,
    dc.customer_key,
    p.order_id,
    p.payment_sequential,
    p.payment_type,
    p.payment_installments,
    p.payment_value,
    current_timestamp as insertion_timestamp
from {{ ref('stg_order_payments') }} as p
inner join {{ ref('stg_orders') }} as o
    on p.order_id = o.order_id
inner join {{ ref('dim_customer') }} as dc
    on o.customer_id = dc.customer_id
