SELECT DISTINCT
     {{ dbt_utils.generate_surrogate_key(['EVENT_TYPE']) }} as EVENT_TYPE_KEY,
    EVENT_TYPE
FROM {{ ref ('silver_historical_user_activity_data') }}