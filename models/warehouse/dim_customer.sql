select
    row_number() over (order by customer_id) as customer_key,
    customer_id,
    customer_unique_id,
    customer_zip_code_prefix,
    customer_city,
    customer_state,
    g.geolocation_key,
    current_timestamp as insertion_timestamp
from {{ ref('stg_customers') }} as c
left join {{ ref('dim_geolocation') }} as g
    on c.customer_zip_code_prefix = g.geolocation_zip_code_prefix
