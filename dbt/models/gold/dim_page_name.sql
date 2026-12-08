SELECT DISTINCT
     {{ dbt_utils.generate_surrogate_key(['PAGE_NAME']) }} as PAGE_NAME_KEY,
    PAGE_NAME
FROM {{ ref ('silver_historical_user_activity_data') }}