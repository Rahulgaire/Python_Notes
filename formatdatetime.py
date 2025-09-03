from datetime import datetime
now=datetime.now()
"""Output
hour:minute:second"""
t=now.strftime("%H:%M:%S")
print(t)
print(type(t))
"""Output
For Example:
17:36:28
<class 'str'>
"""
s1=now.strftime("%m/%d/%y,%H:%M:%S")
print(s1)
print(type(s1))
"""Output
Current Date and time
mm/dd/yy ,hour:month:seconds
06/06/24,17:39:41
<class 'str'>
"""
s2=now.strftime("%d/%m/%y,%H:%M:%S")
print(s2)
print(type(s2))
"""Output
Current Date and time
dd/mm/yy,hour:month:seconds
06/06/24,17:42:41
<class 'str'>
"""
