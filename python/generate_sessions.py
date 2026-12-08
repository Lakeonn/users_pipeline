import pandas as pd
import uuid
import random
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

# Pin to London/Toronto timezone so GitHub Actions (UTC) matches your local date
TORONTO_TZ = ZoneInfo("America/Toronto")
now_toronto = datetime.now(TORONTO_TZ)

# JSONPlaceholder has 10 stable users
USER_IDS = list(range(1, 11))

rows = []

for _ in range(1000):  # Daily session volume
    user_id = random.choice(USER_IDS)

    start = now_toronto.replace(tzinfo=None) - timedelta(
        minutes=random.randint(0, 1440)
    )

    duration = random.randint(1, 120)

    rows.append({
        "session_id": str(uuid.uuid4()),
        "user_id": user_id,
        "session_start": start,
        "session_end": start + timedelta(minutes=duration),
        "device_type": random.choice(
            ["Desktop", "Mobile", "Tablet"]
        ),
        "load_date": now_toronto.date()
    })

df = pd.DataFrame(rows)

file_date = now_toronto.strftime("%Y%m%d")

# Cross-platform path relative to your repo root (works on Windows & GitHub Actions)
repo_root = Path(__file__).resolve().parent.parent
output_dir = repo_root / "datasets" / "users" / "sessions"
output_dir.mkdir(parents=True, exist_ok=True)

output = output_dir / f"user_sessions_{file_date}.csv"

df.to_csv(output, index=False)

print(f"Generated {len(df)} sessions")
print(f"Saved to {output}")