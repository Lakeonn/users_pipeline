import os
import pandas as pd
import requests

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from snowflake.connector import connect
from snowflake.connector.pandas_tools import write_pandas

import logging

logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def build_session():

    retry_strategy = Retry(
        total=4,
        backoff_factor=2,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=frozenset(
            ["GET", "HEAD", "OPTIONS", "PUT", "DELETE"]
        )
    )

    adapter = HTTPAdapter(max_retries=retry_strategy)

    session = requests.Session()

    session.mount("https://", adapter)
    session.mount("http://", adapter)

    return session

def extract_users():

    session = build_session()

    response = session.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=30
    )

    response.raise_for_status()

    df = pd.DataFrame(response.json())

    print(df.columns.tolist())

    df.columns = df.columns.str.upper()

    print(df.columns.tolist())

    return df

def get_snowflake_connection():

    return connect(
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        warehouse=os.getenv("SNOWFLAKE_ETL_WAREHOUSE"),
        database=os.getenv("SNOWFLAKE_DATABASE"),
        schema=os.getenv("SNOWFLAKE_STAGING_SCHEMA")
    )

def load_users(df):

    conn = get_snowflake_connection()

    try:

        conn.cursor().execute(
            "TRUNCATE TABLE API_USERS"
        )

        success, nchunks, nrows, _ = write_pandas(
            conn,
            df,
            "API_USERS"
        )

        print(f"Loaded {nrows} rows")

    finally:
        conn.close()


def main():

    logger.info("Pipeline started")

    try:

        df = extract_users()

        logger.info(
            "Retrieved %s records",
            len(df)
        )

        load_users(df)

        logger.info("Pipeline completed")

    except Exception:

        logger.exception(
            "Pipeline failed"
        )

        raise

if __name__ == "__main__":
    main()
