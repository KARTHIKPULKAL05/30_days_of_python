# Python datetime

# Python has got datetime module to handle date and time.

import datetime
print(dir(datetime))

# output : ['MAXYEAR', 'MINYEAR', 'UTC', '__all__', '__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__', 'date', 'datetime', 'datetime_CAPI', 'time', 'timedelta', 'timezone', 'tzinfo']

# With dir or help built-in commands it is possible to know the available functions in a certain module. As you can see, in the datetime module there are many functions, but we will focus on date, datetime, time and timedelta. Let se see them one by one.

# Getting datetime Information

from datetime import datetime

now = datetime.now()
print(now)  # 2026-12-12 01:36:08.786588

day = now.day # 12
month = now.month # 12
year = now.year # 2026
hour = now.hour # 1
min = now.minute # 43
sec = now.second # 15
timestamps = now.timestamp() # 14514514515.7841160

print(day,month,year)
print(f'{sec},{min},{hour} and {timestamps}')

# Timestamp or Unix timestamp is the number of seconds elapsed from 1st of January 1970 UTC.

# Formatting Date Output Using strftime



from datetime import datetime
new_year = datetime(2026, 12, 12)
print(new_year)     
day = new_year.day
month = new_year.month
year = new_year.year
hour = new_year.hour
minute = new_year.minute
second = new_year.second
print(day, month, year, hour, minute) 
print(f'{day}/{month}/{year}, {hour}:{minute}') 



