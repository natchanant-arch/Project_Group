select distinct
    cast(geolocation_zip_code_prefix as varchar) as geolocation_zip_code_prefix,
    cast(geolocation_lat as decimal(18, 15)) as geolocation_lat,
    cast(geolocation_lng as decimal(18, 15)) as geolocation_lng,
    trim(geolocation_city) as geolocation_city,
    trim(geolocation_state) as geolocation_state
from {{ source('raw', 'olist_geolocation_dataset') }}
