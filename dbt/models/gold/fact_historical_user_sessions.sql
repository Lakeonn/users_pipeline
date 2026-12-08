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
    USER_ID, 
    SESSION_START, 
    SESSION_END,
    {{ dbt_utils.generate_surrogate_key(['DEVICE_TYPE']) }} as DEVICE_KEY,
    LOAD_DATE
FROM {{ ref ('silver_historical_user_session_data')}}

{% if is_incremental() %}
where LOAD_DATE >= (
    select dateadd(day, -7, max(LOAD_DATE))
    from {{ this }}
)
{% endif %}