from array import *
arr=array('i',[]);
n=int(input("Enter the length of an array"));
for val in range(n):
    x=int(input("Enter the next value"));
    arr.append(x);
print(arr);
