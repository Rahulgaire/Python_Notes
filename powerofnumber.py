import math
class power:
    def __init__(self,num,powr):
        self.num=num
        self.powr=powr
        print("{} power {} is ".format(self.num,self.powr),self.num**self.powr)
class number:
    def __init__(self):
        self.num=int(input("Enter Number ="))
        self.powr=int(input("Enter Power ="))
        print(math.pow(self.num,self.powr))
print("Power class")
p1=power(3,2)
p1=power(4,2)
print("Number Class")
n1=number()
n2=number()
