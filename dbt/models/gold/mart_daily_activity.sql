SELECT

    a.date_key,
    d.full_date,

    COUNT(*) AS activity_count,

    COUNT(DISTINCT a.USER_ID) AS unique_users,

    COUNT(DISTINCT a.EVENT_TYPE_KEY) AS event_types_used

FROM {{ ref('fact_historical_user_activity') }} a

INNER JOIN {{ ref('dim_date') }} d
    ON a.date_key = d.date_key

GROUP BY
    a.date_key,
    d.full_date