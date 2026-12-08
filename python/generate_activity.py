import pandas as pd
import uuid
import random
from pathlib import Path
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

# Pin to London/Toronto timezone so file_date matches generate_sessions.py
TORONTO_TZ = ZoneInfo("America/Toronto")
now_toronto = datetime.now(TORONTO_TZ)
file_date = now_toronto.strftime("%Y%m%d")

# Cross-platform paths anchored to your repo root
repo_root = Path(__file__).resolve().parent.parent

sessions_file = repo_root / "datasets" / "users" / "sessions" / f"user_sessions_{file_date}.csv"

activity_dir = repo_root / "datasets" / "users" / "activity"
activity_dir.mkdir(parents=True, exist_ok=True)
activities_file = activity_dir / f"user_activity_{file_date}.csv"

sessions = pd.read_csv(sessions_file)

event_types = [
    "login",
    "page_view",
    "search",
    "add_to_cart",
    "checkout",
    "purchase",
    "logout"
]

pages = [
    "home",
    "products",
    "search",
    "cart",
    "checkout",
    "profile"
]

rows = []

for _, session in sessions.iterrows():
    session_start = pd.to_datetime(session["session_start"])

    session_duration = (
        pd.to_datetime(session["session_end"]) - session_start
    ).total_seconds()

    number_of_events = random.randint(10, 50)

    for _ in range(number_of_events):
        seconds_into_session = random.randint(
            0,
            max(1, int(session_duration))
        )

        rows.append({
            "activity_id": str(uuid.uuid4()),
            "session_id": session["session_id"],
            "user_id": session["user_id"],
            "event_timestamp": session_start + timedelta(seconds=seconds_into_session),
            "event_type": random.choice(event_types),
            "page_name": random.choice(pages),
            "load_date": now_toronto.date()
        })

df = pd.DataFrame(rows)

df.to_csv(activities_file, index=False)

print(f"Generated {len(df)} activities")
print(f"Saved to {activities_file}")