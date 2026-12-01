
# Import datetime module
import datetime

# 1. Get current date
today = datetime.date.today()
print("Today's Date:", today)

# 2. Get current date and time
current = datetime.datetime.now()
print("Current Date and Time:", current)

# 3. Display year, month and day
print("Year:", today.year)
print("Month:", today.month)
print("Day:", today.day)

# 4. Display hour, minute and second
print("Hour:", current.hour)
print("Minute:", current.minute)
print("Second:", current.second)

# 5. Create custom date
my_date = datetime.date(2026, 12, 1)
print("Custom Date:", my_date)

# 6. Create custom time
my_time = datetime.time(10, 30, 45)
print("Custom Time:", my_time)

# 7. Format date and time
formatted = current.strftime("%d-%m-%Y")
print("Formatted Date:", formatted)

# 8. Display day name
day_name = current.strftime("%A")
print("Day Name:", day_name)

# 9. Display month name
month_name = current.strftime("%B")
print("Month Name:", month_name)

# 10. Add days using timedelta
future_date = today + datetime.timedelta(days=10)
print("After 10 Days:", future_date)

# 11. Subtract days
past_date = today - datetime.timedelta(days=5)
print("5 Days Before:", past_date)

# 12. Calculate difference between dates
date1 = datetime.date(2026, 12, 1)
date2 = datetime.date(2026, 12, 10)

difference = date2 - date1

print("Date Difference:", difference.days, "Days")
