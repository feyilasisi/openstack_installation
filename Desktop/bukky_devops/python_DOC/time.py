import datetime
from datetime import timedelta, timezone

# Current time and date
now = datetime.datetime.now()
print("Current date and time:", now)

utcNow = datetime.datetime.utcnow()
print("Current UTC date and time:", utcNow)

# today's date
today = datetime.date.today()
print("Today's date:", today)

future = now + timedelta(days=2, hours=2, minutes=5, seconds=3)
print("Two days from now:", future)
print("Time difference between future and now:", future - now)


# formatted date and time
formatted_date = now.strftime("%Y-%m-%d %H:%M:%S")
print("Formatted date and time:", formatted_date)

# ISO format
iso_date = now.isoformat()
print("ISO format date and time:", iso_date)

# Get current datetime in UTC with timezone
dt = datetime.datetime.now(timezone.utc)
print("UTC Datetime:", dt)
