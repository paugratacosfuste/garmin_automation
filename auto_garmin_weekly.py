import os
import json
import pandas as pd
from datetime import date, timedelta
from garminconnect import Garmin
from dotenv import load_dotenv

# Load credentials from .env
load_dotenv()
email = os.getenv("GARMIN_EMAIL")
password = os.getenv("GARMIN_PASSWORD")

api = Garmin(email, password)
api.login()

# --- SETTINGS ---
today = date.today()
days = [today - timedelta(days=i) for i in range(7)]
data_dir = os.path.expanduser("~/Desktop/Garmin/data")
os.makedirs(data_dir, exist_ok=True)

# --- WELLNESS ---
wellness_records = [api.get_user_summary(d.isoformat()) for d in days]
wellness_csv = f"{data_dir}/wellness.csv"

if os.path.exists(wellness_csv):
    df_old = pd.read_csv(wellness_csv)
    df_new = pd.DataFrame(wellness_records)
    df_all = pd.concat([df_old, df_new]).drop_duplicates(subset=["calendarDate"])
else:
    df_all = pd.DataFrame(wellness_records)
df_all.to_csv(wellness_csv, index=False)

# --- ACTIVITIES ---
activities = api.get_activities(0, 50)
activities_csv = f"{data_dir}/activities.csv"

if os.path.exists(activities_csv):
    df_old = pd.read_csv(activities_csv)
    df_new = pd.DataFrame(activities)
    df_all = pd.concat([df_old, df_new]).drop_duplicates(subset=["activityId"])
else:
    df_all = pd.DataFrame(activities)
df_all.to_csv(activities_csv, index=False)

api.logout()

log_file = f"{data_dir}/run_log.txt"
with open(log_file, "a") as f:
    f.write(f"Run completed {today.isoformat()} — {len(df_all)} activities total\n")

print("Weekly Garmin data updated successfully.")
