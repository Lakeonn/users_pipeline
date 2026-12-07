SELECT
    *, 
    CASE
        WHEN DBT_VALID_TO IS NULL THEN 1
        ELSE 0
    END AS IS_CURRENT
FROM {{ ref ('silver_historical_user_preferences_data')}}