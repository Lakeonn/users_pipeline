SELECT
    d.DEVICE_TYPE,
    COUNT(*) AS total_sessions,
    COUNT(DISTINCT s.USER_ID) AS unique_users
FROM {{ ref('fact_historical_user_sessions') }} s
INNER JOIN {{ ref('dim_device_types') }} d
    ON s.DEVICE_KEY = d.DEVICE_KEY
GROUP BY
    d.DEVICE_TYPE