n=input("Enter String:");
print("Your String =",n)
rn=""
count=len(n)
while count>0:
    rn=rn+n[count-1]
    count=count-1
print("Reversed String =",rn)
