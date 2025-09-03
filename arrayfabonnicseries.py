from array import *;
array1=array('i',[0,1]);
for val in range(15):
    a=array1[val]+array1[val+1];
    array1.append(a);
print(array1);
