{% snapshot silver_historical_user_preferences_data %}

{{
    config(
      target_schema='SILVER',
      unique_key='USER_ID',
      strategy='timestamp',
      updated_at='LAST_UPDATED', 
      invalidate_hard_deletes=True
    )
}}

SELECT
    USER_ID, 
    PREFERRED_LANGUAGE, 
    THEME, 
    EMAIL_NOTIFICATIONS,
    MARKETING_OPT_IN, 
    LAST_UPDATED, 
    LOAD_DATE
FROM {{ ref('silver__current_state_user_preference_data') }}

{% endsnapshot %}
