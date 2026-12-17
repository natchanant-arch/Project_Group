select
    row_number() over (order by oi.order_id, oi.order_item_id) as sales_key,
    cast(strftime(cast(o.order_purchase_timestamp as date), '%Y%m%d') as integer) as order_date_key,
    dc.customer_key,
    dp.product_key,
    ds.seller_key,
    oi.order_id,
    oi.order_item_id,
    o.order_status,
    oi.price,
    oi.freight_value,
    oi.price + oi.freight_value as total_amount,
    oi.shipping_limit_date,
    current_timestamp as insertion_timestamp
from {{ ref('stg_order_items') }} as oi
inner join {{ ref('stg_orders') }} as o
    on oi.order_id = o.order_id
inner join {{ ref('dim_customer') }} as dc
    on o.customer_id = dc.customer_id
inner join {{ ref('dim_product') }} as dp
    on oi.product_id = dp.product_id
inner join {{ ref('dim_seller') }} as ds
    on oi.seller_id = ds.seller_id
