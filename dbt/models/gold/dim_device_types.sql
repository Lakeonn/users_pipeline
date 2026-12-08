SELECT DISTINCT
     {{ dbt_utils.generate_surrogate_key(['DEVICE_TYPE']) }} as DEVICE_KEY,
    DEVICE_TYPE
FROM {{ ref ('silver_historical_user_session_data') }}