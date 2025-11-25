#import the date time module. define a funciton get_day_of_week that takes a date string in YYYY--MM-DD format and use datetime.strptime() to convert the date string into a datetime objecg and then use strftime(%A) tp get thje dau of the week .

import datetime

def get_day_of_week(date_string):
    date_object = datetime.datetime.strptime(date_string, "%Y-%m-%d")
    return date_object.strftime("%A")

date_input = input("Enter a date (YYYY-MM-DD): ")
day_of_week = get_day_of_week(date_input)
print(f"The day of the week for {date_input} is {day_of_week}.")