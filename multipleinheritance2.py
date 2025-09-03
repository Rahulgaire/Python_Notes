class cal1:
    def sum1(self,a,b):

+/=

return a+b
class cal2(cal1):
    def mul1(self,a,b):
        return a*b
class cal3(cal2):
    def div1(self,a,b):
        return a/b
c=cal3()
print("Sum is ",c.sum1(10,20))
print("Mul is ",c.mul1(10,20))
print("Div is",c.div1(10,20))
        
