USE ROLE ACCOUNTADMIN; 

USE WAREHOUSE ETL_WH; 

--USE DATABASE DEV; 

USE SCHEMA BRONZE;

-- Built to only create it again if it does not exist. 
CREATE STAGE IF NOT EXISTS raw_stage; 

-- Was run in Snowflake CLI. 
PUT file://C:/Users/letov/Projects/datasets/users/user_preferences.csv
@raw_stage/preferences
AUTO_COMPRESS=TRUE
OVERWRITE=TRUE;
