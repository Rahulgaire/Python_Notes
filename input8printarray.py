from array import *
array1=array('i',[]);
for val in range(8):
    num=int(input("Enter a number ="));
    array1.append(num);
for val in array1:
    if val%7==0:
        print(val,end=" ");
