select
    cast(seller_id as varchar) as seller_id,
    cast(seller_zip_code_prefix as varchar) as seller_zip_code_prefix,
    nullif(trim(seller_city), '') as seller_city,
    upper(nullif(trim(seller_state), '')) as seller_state
from {{ source('olist', 'olist_sellers_dataset') }}
