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
    USER_ID, 
    TO_NUMBER(
        TO_CHAR(EVENT_TIMESTAMP, 'YYYYMMDD')
    ) AS DATE_KEY,
    EVENT_TIMESTAMP,
    {{ dbt_utils.generate_surrogate_key(['EVENT_TYPE']) }} as EVENT_TYPE_KEY,
    {{ dbt_utils.generate_surrogate_key(['PAGE_NAME']) }} as PAGE_NAME_KEY, 
    LOAD_DATE
FROM {{ ref ('silver_historical_user_activity_data')}}

{% if is_incremental() %}
where LOAD_DATE >= (
    select dateadd(day, -7, max(LOAD_DATE))
    from {{ this }}
)
{% endif %}