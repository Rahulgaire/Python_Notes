from datetime import datetime,date
t1=date(year=2018,month=7,day=12)
t2=date(year=2019,month=12,day=23)
t3=t2-t1
print(t3)
print(type(t3))
"""Output 
529 days, 0:00:00
<class 'datetime.timedelta'>"""
t4=datetime(year=2018,month=7,day=12,hour=7,minute=9,second=33)
t5=datetime(year=2019,month=6,day=10,hour=5,minute=55,second=13)
t6=t4-t5
"""Output
-333 days, 1:14:20
<class 'datetime.timedelta'>"""
print(t6)
print(type(t6))
