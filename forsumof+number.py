sum=0;
x=int(input("Enter How many numbers you want to input ="));
for val in range(x):
    num1=int(input("Enter Number ="));
    if num1>0:
      sum+=num1;
print("Sum of positive numbers is ",sum);
