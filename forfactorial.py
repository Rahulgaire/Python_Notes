fac=1;
num=int(input("Enter how many numbers you want to check"));
for val in range(num,0,-1):
    fac*=val;
print("Factorial of given number is ",fac);
