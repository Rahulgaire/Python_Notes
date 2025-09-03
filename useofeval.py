print("Enter elements separated by comma for tuple")
t1=[eval(e) for e in input().split(',')]
t2=tuple(t1)
temp=t2
print(t2)
if temp==t2:
    print("Same")
else:
    print("Not Same")
    
