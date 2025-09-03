import datetime
"""year.month.day hour.minute.seconds.microsecond"""
dt_now=datetime.datetime.now()
print(dt_now)
"""class <datetime.datetime"""
print(type(dt_now))
"""year"""
print(dt_now.year)
"""defines type (int,char,float"""
print(type(dt_now.year))
dt=datetime.datetime(2023,4,1,20,15,30,2000)
"""datetime Object"""
"""Current date"""
d=dt.date()
print(d)
"""<dateime.date>"""
print(type(d))
"""Current Time"""
t=dt.time()
print(t)
"""<dateime.time>"""
print(type(t))
"""Combine Date and Time Seprately"""
print(datetime.datetime.combine(d,t))
"""Today's Date"""
d_today=datetime.date.today()
print(d_today)
"""<dateime.date>"""
print(type(d_today))
"""Month"""
print(d_today.month)
"""Micro second"""
t_now=datetime.datetime.now().time()
print(t_now.microsecond)
