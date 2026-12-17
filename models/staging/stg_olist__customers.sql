select
    cast(customer_id as varchar) as customer_id,
    cast(customer_unique_id as varchar) as customer_unique_id,
    cast(customer_zip_code_prefix as varchar) as customer_zip_code_prefix,
    nullif(trim(customer_city), '') as customer_city,
    upper(nullif(trim(customer_state), '')) as customer_state
from {{ source('olist', 'olist_customers_dataset') }}
