import pandas as pd
import uuid
import random
from pathlib import Path
from datetime import datetime, timedelta

# Today's sessions file

file_date = datetime.now().strftime("%Y%m%d")

sessions_file = Path(
    rf"C:\Users\letov\Projects\datasets\users\sessions\user_sessions_{file_date}.csv"
)

activities_file = Path(
    rf"C:\Users\letov\Projects\datasets\users\activity\user_activity_{file_date}.csv"
)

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

    session_start = pd.to_datetime(
        session["session_start"]
    )

    session_duration = (
        pd.to_datetime(session["session_end"])
        - session_start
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
            "event_timestamp":
                session_start +
                timedelta(seconds=seconds_into_session),
            "event_type":
                random.choice(event_types),
            "page_name":
                random.choice(pages),
            "load_date":
                datetime.now().date()
        })

df = pd.DataFrame(rows)

df.to_csv(
    activities_file,
    index=False
)

print(f"Generated {len(df)} activities")
print(f"Saved to {activities_file}")