{{
    config(
        materialized='incremental',
        unique_key='LOAD_DATE',
        incremental_strategy='delete+insert', 
        on_schema_change='sync_all_columns'
    )
}}

SELECT 
    SESSION_ID, 
    TRY_CAST(USER_ID AS INT) AS USER_ID, 
    TRY_CAST(SESSION_START AS DATETIME) AS SESSION_START, 
    TRY_CAST(SESSION_END AS DATETIME) AS SESSION_END,
    DEVICE_TYPE, 
    TRY_CAST(LOAD_DATE AS DATE) AS LOAD_DATE
FROM {{ source('bronze', 'USER_SESSIONS') }}

{% if is_incremental() %}
WHERE TRY_CAST(LOAD_DATE AS DATE) >= (
    SELECT DATEADD(day, -7, MAX(LOAD_DATE))
    FROM {{ this }}
)
{% endif %}