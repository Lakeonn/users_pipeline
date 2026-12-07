SELECT
    SEGMENT_CODE, 
    SEGMENT_NAME, 
    MONTHLY_SPEND_MIN, 
    MONTHLY_SPEND_MAX
FROM {{ ref( 'customer_segments' ) }}