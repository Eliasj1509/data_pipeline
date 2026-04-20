-- Crea una tabla cuando se ejecute el run de dbt
-- Lee el source desde el archivo sources.yml
-- Basicamente hace esto:
-- SELECT * FROM dev.raw_weather_data;
{{config (
    materialized='table',
    unique_key='id'
)}}

with source as (
    select * from {{source ('dev', 'raw_weather_data')}}
),

delete_duplicados as (
    select *,
    row_number() over(partition by time order by inserted_at) as rn
    from source
)


select 
    id,
    city,
    temperature,
    wheater_descritions,
    wind_speed,
    time as weather_time_local,
    (inserted_at + (utc_offset || 'hours') :: interval) as inserted_as_local
from delete_duplicados where rn = 1