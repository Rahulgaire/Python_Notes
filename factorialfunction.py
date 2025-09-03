def fact(a):
    fac=1;
    for val in range(a,1,-1):
        fac=fac*val;
    return fac;
num=int(input("Enter a number for its factorial ="));
print("Factorial of ",num," is ",fact(num));
