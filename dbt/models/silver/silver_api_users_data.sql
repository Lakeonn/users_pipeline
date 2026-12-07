SELECT
    TRY_CAST(ID AS INT) AS ID,
    NAME,
    USERNAME,
    EMAIL,
    ADDRESS,
    PHONE,
    WEBSITE,
    COMPANY, 
    LOAD_DATE,  
    LOAD_TIME
FROM {{ source ('bronze', 'RAW_API_USERS')}}