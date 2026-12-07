{{
    config(
        materialized='incremental',
        unique_key='ACTIVITY_ID',
        incremental_strategy='merge', 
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
from {{ source('bronze', 'USER_ACTIVITY') }}

{% if is_incremental() %}
where LOAD_DATE >= (
    select dateadd(day, -7, max(LOAD_DATE))
    from {{ this }}
)
{% endif %}