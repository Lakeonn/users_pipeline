import pandas as pd
import uuid
import random
from datetime import datetime, timedelta
from pathlib import Path

# Load users from API extract
users = pd.read_csv("users.csv")

rows = []

for _ in range(1000):  # Daily session volume

    user_id = random.choice(users["id"].tolist())

    start = datetime.now() - timedelta(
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
        "load_date": datetime.now().date()
    })

# Create DataFrame
df = pd.DataFrame(rows)

# Create daily filename
file_date = datetime.now().strftime("%Y%m%d")

output = Path(
    f"user_sessions_{file_date}.csv"
)

# Save file
df.to_csv(output, index=False)

print(f"Generated {len(df)} sessions")
print(f"Saved to {output}")