SELECT
    e.EVENT_TYPE,
    COUNT(*) AS total_events,
    COUNT(DISTINCT a.USER_ID) AS unique_users
FROM {{ ref('fact_historical_user_activity') }} a
INNER JOIN {{ ref('dim_event_type') }} e
    ON a.EVENT_TYPE_KEY = e.EVENT_TYPE_KEY
GROUP BY
    e.EVENT_TYPE