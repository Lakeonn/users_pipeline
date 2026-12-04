import pandas as pd
import random
from datetime import datetime

users = pd.read_csv("users.csv")

languages = ["English", "French", "Spanish"]
themes = ["Light", "Dark"]

preferences = []

for _, user in users.iterrows():
    preferences.append({
        "user_id": user["id"],
        "preferred_language": random.choice(languages),
        "theme": random.choice(themes),
        "email_notifications": random.choice([True, False]),
        "marketing_opt_in": random.choice([True, False]),
        "last_updated": datetime.now()
    })

pd.DataFrame(preferences).to_csv(
    "user_preferences.csv",
    index=False
)

print("Generated user_preferences.csv")