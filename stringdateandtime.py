from datetime import datetime,date
date_string="12 November ,2024"
print(date_string)
print(type(date_string))
"""Output
12 November, 2024
<class 'str'>"""
d1=datetime.strptime(date_string, "%d %B ,%Y")
print(d1)
print(type(d1))
"""Output
2024-11-12 00:00:00
<class 'datetime.datetime'>"""
