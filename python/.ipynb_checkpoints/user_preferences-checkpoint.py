import pandas as pd
import random
from datetime import datetime
from pathlib import Path

output = Path(
    r"C:\Users\letov\Projects\datasets\users\user_preferences.csv"
)

languages = ["English", "French", "Spanish"]
themes = ["Light", "Dark"]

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
            "last_updated": datetime.now(),
            "load_date": datetime.now().date()
        })

    df = pd.DataFrame(rows)

# Subsequent runs - change one user
else:

    df = pd.read_csv(output)

    change_user = random.choice(df["user_id"].tolist())

    idx = df[df["user_id"] == change_user].index[0]

    df.loc[idx, "preferred_language"] = random.choice(languages)
    df.loc[idx, "theme"] = random.choice(themes)
    df.loc[idx, "email_notifications"] = random.choice([True, False])
    df.loc[idx, "marketing_opt_in"] = random.choice([True, False])
    df.loc[idx, "last_updated"] = datetime.now()
    df.loc[idx, "load_date"] = datetime.now().date()

    print(f"Updated user_id {change_user}")

# Overwrite file with latest state
df.to_csv(output, index=False)

print(f"Saved to {output}")