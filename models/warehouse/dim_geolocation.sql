with geolocation_by_zip as (
    select
        geolocation_zip_code_prefix,
        avg(geolocation_lat) as geolocation_lat,
        avg(geolocation_lng) as geolocation_lng,
        mode(nullif(geolocation_city, '')) as geolocation_city,
        mode(nullif(geolocation_state, '')) as geolocation_state
    from {{ ref('stg_geolocation') }}
    where geolocation_zip_code_prefix is not null
    group by geolocation_zip_code_prefix
)

select
    row_number() over (order by geolocation_zip_code_prefix) as geolocation_key,
    geolocation_zip_code_prefix,
    geolocation_lat,
    geolocation_lng,
    geolocation_city,
    geolocation_state,
    current_timestamp as insertion_timestamp
from geolocation_by_zip
