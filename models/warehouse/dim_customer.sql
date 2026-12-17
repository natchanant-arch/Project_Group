select
    row_number() over (order by customer_id) as customer_key,
    customer_id,
    customer_unique_id,
    customer_zip_code_prefix,
    customer_city,
    customer_state,
    current_timestamp as insertion_timestamp
from {{ ref('stg_customers') }}
