SELECT
    *
FROM {{ ref ('silver_historical_user_preferences_data')}}
WHERE DBT_VALID_TO IS NULL