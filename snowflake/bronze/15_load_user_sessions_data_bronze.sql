USE ROLE ACCOUNTADMIN; 

USE WAREHOUSE ETL_WH; 

--USE DATABASE DEV;

USE SCHEMA BRONZE;

--CREATE STAGE IF NOT EXISTS raw_stage;

-- Was run in Snowflake CLI. 
--PUT file://C:/Users/letov/Projects/datasets/users/sessions/*.csv
--@RAW_STAGE/sessions
--AUTO_COMPRESS=TRUE;

LIST @raw_stage/sessions;

COPY INTO USER_SESSIONS
FROM @raw_stage/sessions
FILE_FORMAT = (TYPE = CSV SKIP_HEADER = 1);

