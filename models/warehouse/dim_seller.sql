select
    row_number() over (order by seller_id) as seller_key,
    seller_id,
    seller_zip_code_prefix,
    seller_city,
    seller_state,
    g.geolocation_key,
    current_timestamp as insertion_timestamp
from {{ ref('stg_sellers') }} as s
left join {{ ref('dim_geolocation') }} as g
    on s.seller_zip_code_prefix = g.geolocation_zip_code_prefix
