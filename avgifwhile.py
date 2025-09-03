n=int(input("Enter Value of n  =" ));
sum=0;
a=1;
while a<=n:
    num=int(input("Enter a number to check ="));
    if a%2==0:
        sum+=a;
        count=count+1;
        a=a+1;
avg=float(sum)/a;
print("Average of Given number =",avg);
        
        
