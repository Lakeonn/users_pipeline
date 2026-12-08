import gzip
import os
import random
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
from dotenv import load_dotenv
from snowflake.connector import connect

load_dotenv()

TORONTO_TZ = ZoneInfo("America/Toronto")
now_toronto = datetime.now(TORONTO_TZ)

repo_root = Path(__file__).resolve().parent.parent
output_dir = repo_root / "datasets" / "users"
output_dir.mkdir(parents=True, exist_ok=True)
output = output_dir / "user_preferences.csv"

languages = ["English", "French", "Spanish"]
themes = ["Light", "Dark"]

# Try fetching yesterday's staged file from Snowflake so we only update 1 user
conn = connect(
    account=os.environ["SNOWFLAKE_ACCOUNT"],
    user=os.environ["SNOWFLAKE_USER"],
    password=os.environ["SNOWFLAKE_PASSWORD"],
    database=os.environ["SNOWFLAKE_DATABASE"],
    schema="BRONZE",
    warehouse=os.getenv("SNOWFLAKE_ETL_WAREHOUSE", "ETL_WH"),
)

try:
    with conn.cursor() as cur:
        cur.execute("CREATE STAGE IF NOT EXISTS raw_stage")
        try:
            cur.execute(
                f"GET @RAW_STAGE/preferences/user_preferences.csv.gz file://{output_dir.resolve().as_posix()}/"
            )
        except Exception:
            print("No existing user_preferences.csv.gz found in stage; running initial seed.")
finally:
    conn.close()

gz_file = output_dir / "user_preferences.csv.gz"
if gz_file.exists():
    with gzip.open(gz_file, "rt", encoding="utf-8") as f_in:
        output.write_text(f_in.read(), encoding="utf-8")
    gz_file.unlink()

# First run - create file
if not output.exists():
    rows = []
    for user_id in range(1, 11):
        rows.append({
            "user_id": user_id,
            "preferred_language": random.choice(languages),
            "theme": random.choice(themes),
            "email_notifications": random.choice([True, False]),
            "marketing_opt_in": random.choice([True, False]),
            "last_updated": now_toronto.replace(tzinfo=None),
            "load_date": now_toronto.date(),
        })
    df = pd.DataFrame(rows)
    print("Initial run: created preferences for 10 users")

# Subsequent runs - change one user
else:
    df = pd.read_csv(output)
    change_user = random.choice(df["user_id"].tolist())
    idx = df[df["user_id"] == change_user].index[0]

    df.loc[idx, "preferred_language"] = random.choice(languages)
    df.loc[idx, "theme"] = random.choice(themes)
    df.loc[idx, "email_notifications"] = random.choice([True, False])
    df.loc[idx, "marketing_opt_in"] = random.choice([True, False])
    df.loc[idx, "last_updated"] = now_toronto.replace(tzinfo=None).isoformat(sep=" ")
    df.loc[idx, "load_date"] = str(now_toronto.date())

    print(f"Updated user_id {change_user}")

df.to_csv(output, index=False)
print(f"Saved to {output}")