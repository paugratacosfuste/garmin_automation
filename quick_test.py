import os
from datetime import date
from garminconnect import Garmin

email = os.getenv("GARMIN_EMAIL")
password = os.getenv("GARMIN_PASSWORD")

api = Garmin(email, password)
api.login()

summary = api.get_user_summary(date.today().isoformat())
print("Today's summary:")
print(summary)

api.logout()

