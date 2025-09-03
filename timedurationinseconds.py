from datetime import timedelta
t=timedelta(days=5,hours=1,seconds=33,microseconds=233423)
print(t.total_seconds())
print(type(t.total_seconds()))
"""Output
435633.233423
<class 'float'>"""
print(t.total_hours())
