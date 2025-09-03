from array import *
a=[];
print("Array 1 =")
for i in range(2):
    b=[];
    for j in range(2):
        z=int(input("Enter value ="));
        b.append(z)
    a.append(b);
print(a);
x=[];
print("Array 2 =")
for i in range(2):
    b=[];
    for j in range(2):
        z=int(input("Enter value ="));
        b.append(z);
    x.append(b);
print(x);
y=[];
for i in range(2):
    b=[];
    for j in range(2):
        num=a[i][j]+x[i][j];
        b.append(num);
    y.append(b);
print(y);
