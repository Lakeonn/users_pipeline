{{
    config(
        materialized='incremental',
        unique_key='SESSION_ID',
        incremental_strategy='merge', 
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
from {{ source('bronze', 'USER_SESSIONS') }}

{% if is_incremental() %}
where LOAD_DATE >= (
    select dateadd(day, -7, max(LOAD_DATE))
    from {{ this }}
)
{% endif %}