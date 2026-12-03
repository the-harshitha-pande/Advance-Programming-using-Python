#An attendance system records the current data and time whenever attendence is entered
from datetime import datetime
current=datetime.now()
print("\n---Attendance Date Tracker--")
print("current date and time:",current)
print("Day:",current.day)
print("Month:",current.month)
print("Year:",current.year)
print("Date:",current.date())
print("Time:",current.time())

current=datetime.now()
print("Date:", current.strftime("%d-%n-%Y"))
print("Time:", current.strftime("%H:%M:%S"))

