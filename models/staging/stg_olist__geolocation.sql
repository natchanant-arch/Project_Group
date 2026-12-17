select
    cast(geolocation_zip_code_prefix as varchar) as geolocation_zip_code_prefix,
    cast(geolocation_lat as numeric) as geolocation_lat,
    cast(geolocation_lng as numeric) as geolocation_lng,
    nullif(trim(geolocation_city), '') as geolocation_city,
    upper(nullif(trim(geolocation_state), '')) as geolocation_state
from {{ source('olist', 'olist_geolocation_dataset') }}
