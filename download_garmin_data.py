import os, json
from datetime import date, timedelta
from garminconnect import Garmin

email = os.getenv("GARMIN_EMAIL")
password = os.getenv("GARMIN_PASSWORD")

api = Garmin(email, password)
api.login()

# ---- WELLNESS (last 7 days) ----
today = date.today()
days = [today - timedelta(days=i) for i in range(7)]
wellness_data = [api.get_user_summary(d.isoformat()) for d in days]

# ---- ACTIVITIES (last 20 items) ----
activities = api.get_activities(0, 20)  # start index 0, limit 20

api.logout()

# ---- SAVE FILES ----
base = os.path.expanduser("~/Desktop/Garmin/data")
os.makedirs(base, exist_ok=True)

with open(f"{base}/wellness_last7days.json", "w") as f:
    json.dump(wellness_data, f, indent=2)

with open(f"{base}/activities_last20.json", "w") as f:
    json.dump(activities, f, indent=2)

print("Saved:")
print(f"- 7 days of wellness → {base}/wellness_last7days.json")
print(f"- 20 activities → {base}/activities_last20.json")
