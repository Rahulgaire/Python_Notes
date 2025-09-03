n=int(input("Enter the Value of n Numbers"));
a=1;
sum=0;
count=0;
while a<=n:
        num=int(input("Enter Vaue to check")); 
        if num%2==0:
            sum=sum+num;
            count=count+1;
        a=a+1;
avg=sum/count;
print("Sum is ",sum);
print("Average of N Numbers =",avg);
        
