"""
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
"""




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
    """
    Creates a requests session with retry logic.

    If transient API errors occur,
    requests will retry automatically.
    """

    retry_strategy = Retry(
        total=4,
        backoff_factor=2,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=frozenset(
            ["GET", "HEAD", "OPTIONS", "PUT", "DELETE"]
        )
    )

    adapter = HTTPAdapter(
        max_retries=retry_strategy
    )

    session = requests.Session()

    session.mount("https://", adapter)
    session.mount("http://", adapter)

    return session


def get_snowflake_connection():
    """
    Create a Snowflake connection using
    environment variables.
    """

    return connect(
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        warehouse=os.getenv("SNOWFLAKE_ETL_WAREHOUSE"),
        database=os.getenv("SNOWFLAKE_DATABASE"),
        schema=os.getenv("SNOWFLAKE_STAGING_SCHEMA")
    )


def truncate_target_table(conn):
    """
    Full refresh pattern:

    Remove existing rows before loading
    fresh data from the API.
    """

    conn.cursor().execute(
        "TRUNCATE TABLE API_USERS"
    )

    logger.info(
        "API_USERS table truncated"
    )


def load_users(conn, df):
    """
    Load a batch of records into Snowflake.

    The existing connection is reused for all pages.
    """

    success, nchunks, nrows, _ = write_pandas(
        conn,
        df,
        "API_USERS"
    )

    logger.info(
        "Loaded %s rows",
        nrows
    )

    print(f"Loaded {nrows} rows")


def extract_and_load_users(conn):
    """
    Extract API data and load each page
    individually.

    This avoids building huge DataFrames in memory.

    JSONPlaceholder only has one page,
    but the structure is ready for a
    real paginated API.
    """

    session = build_session()

    page = 1

    while True:

        logger.info(
            "Requesting page %s",
            page
        )

        response = session.get(
            "https://jsonplaceholder.typicode.com/users",
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        # Most paginated APIs return an empty
        # response when no additional pages exist.
        if not data:

            logger.info(
                "No more pages found"
            )

            break

        logger.info(
            "Retrieved %s rows from page %s",
            len(data),
            page
        )

        df = pd.DataFrame(data)

        df.columns = df.columns.str.upper()

        load_users(
            conn,
            df
        )

        # JSONPlaceholder does not actually
        # support pagination on this endpoint.
        #
        # Remove this break and uncomment
        # page += 1 when using a real API.
        break

        # page += 1


def main():

    logger.info(
        "Pipeline started"
    )

    conn = None

    try:

        conn = get_snowflake_connection()

        # Truncate once at the beginning
        # instead of for every batch/page.
        truncate_target_table(conn)

        extract_and_load_users(conn)

        logger.info(
            "Pipeline completed successfully"
        )

    except Exception:

        logger.exception(
            "Pipeline failed"
        )

        raise

    finally:

        if conn:

            conn.close()

            logger.info(
                "Snowflake connection closed"
            )


if __name__ == "__main__":
    main()