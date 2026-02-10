# Import the calendar library
import calendar

# Function to print a calendar for a specific month and year
def print_month_calendar(year, month):
    cal = calendar.month(year, month)    # Returns a string representation of the month
    return cal

# Using the function
year = 2026
month = 1

month_cal = print_month_calendar(year, month)
print(month_cal)
