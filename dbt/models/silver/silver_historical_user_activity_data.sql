{{
    config(
        materialized='incremental',
        unique_key='LOAD_DATE',
        incremental_strategy='delete+insert', 
        on_schema_change='sync_all_columns'
    )
}}

SELECT 
    ACTIVITY_ID, 
    SESSION_ID, 
    TRY_CAST(USER_ID AS INT) AS USER_ID, 
    TRY_CAST(EVENT_TIMESTAMP AS DATETIME) AS EVENT_TIMESTAMP,
    EVENT_TYPE, 
    PAGE_NAME, 
    TRY_CAST(LOAD_DATE AS DATE) AS LOAD_DATE
FROM {{ source('bronze', 'USER_ACTIVITY') }}

{% if is_incremental() %}
WHERE TRY_CAST(LOAD_DATE AS DATE) >= (
    SELECT DATEADD(day, -7, MAX(LOAD_DATE))
    FROM {{ this }}
)
{% endif %}