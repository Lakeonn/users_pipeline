USE ROLE ACCOUNTADMIN; 

USE WAREHOUSE ETL_WH; 

--USE DATABASE DEV;

USE SCHEMA BRONZE;

--CREATE STAGE IF NOT EXISTS raw_stage;

-- Was run in Snowflake CLI. 
--PUT file://../datasets/users/activity/*.csv
--@RAW_STAGE/activity
--AUTO_COMPRESS = TRUE
--OVERWRITE = TRUE;

LIST @raw_stage/activity;

COPY INTO USER_ACTIVITY
FROM @raw_stage/activity
FILE_FORMAT = (TYPE = CSV SKIP_HEADER = 1)
ON_ERROR = 'ABORT_STATEMENT';

