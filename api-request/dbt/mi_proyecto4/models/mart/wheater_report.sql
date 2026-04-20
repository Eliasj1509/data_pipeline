{{config (
    materialized='table',
    unique_key='id'
)}}

select 
    city,
    temperature,
    wheater_descritions,
    wind_speed,
    weather_time_local
from {{ ref ('staging')}}