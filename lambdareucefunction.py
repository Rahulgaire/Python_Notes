from functools import reduce 
list1=[5,8,10,20,50,100]
sum=reduce((lambda x,y:x+y),list1)
print(sum)