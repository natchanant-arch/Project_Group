select
    row_number() over (order by r.review_id) as review_key,
    cast(strftime(cast(o.order_purchase_timestamp as date), '%Y%m%d') as integer) as order_date_key,
    dc.customer_key,
    r.review_id,
    r.order_id,
    r.review_score,
    r.review_comment_title,
    r.review_comment_message,
    r.review_creation_date,
    r.review_answer_timestamp,
    current_timestamp as insertion_timestamp
from {{ ref('stg_order_reviews') }} as r
inner join {{ ref('stg_orders') }} as o
    on r.order_id = o.order_id
inner join {{ ref('dim_customer') }} as dc
    on o.customer_id = dc.customer_id
